#!/usr/bin/env python3
"""keyword-trends: what people are typing today, from free sources, with no invented numbers.

Four sources, each carrying its own honest label:

  youtube_autocomplete    Google's own YouTube suggest endpoint (ds=yt). Returns the exact wording
                          people type and Google's ordering score for it. It is not a search count.
  trends_rss              Google Trends "Trending Now" daily feed per country. Carries Google's
                          approximate traffic bucket (e.g. "2000+"), approximate by Google's wording.
  trends_explore_youtube  Google Trends with the YouTube Search property. Returns a relative interest
                          index 0-100 inside the compared set, plus related and rising queries.
                          Relative, never absolute. Often rate-limited (HTTP 429) from a server; when
                          it is, this script records "not measured" instead of guessing.
  studio_research         YouTube Studio > Research. Needs the channel owner's signed-in session, so
                          this script cannot read it. Read it in the cloud browser and pass the result
                          in through --supplement, or leave it unmeasured.

Nothing here estimates, extrapolates or fills a gap. A source that fails is reported as failed.
"""
import argparse, datetime, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/131.0.0.0 Safari/537.36")
NS_HT = "https://trends.google.com/trending/rss"

AR_FOLD = {"أ": "ا", "إ": "ا", "آ": "ا", "ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي", "ـ": ""}


def now_iso():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def norm(s):
    """Fold Arabic spelling variants so a niche term matches however it was typed."""
    s = "".join(AR_FOLD.get(ch, ch) for ch in s)
    s = re.sub(r"[\u064B-\u0652\u0670]", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def niche_flags(query, niche, exclude):
    q = norm(query)
    return [t for t in niche if norm(t) in q], [t for t in exclude if norm(t) in q]


def get(url, headers=None, tries=3, backoff=6, timeout=25):
    """GET with retries. Returns (status, body). Never raises for an HTTP status."""
    h = {"User-Agent": UA, "Accept-Language": "ar,en;q=0.8"}
    if headers:
        h.update(headers)
    last = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code in (429, 500, 502, 503) and i < tries - 1:
                time.sleep(backoff * (i + 1))
                continue
            return e.code, ""
        except Exception as e:
            last = repr(e)
            if i < tries - 1:
                time.sleep(backoff * (i + 1))
                continue
            return None, ""
    return last, ""


def autocomplete(seed, hl, gl):
    q = urllib.parse.urlencode({"client": "chrome", "ds": "yt", "hl": hl, "gl": gl, "q": seed})
    status, body = get("https://suggestqueries.google.com/complete/search?" + q, tries=2, backoff=3)
    if status != 200 or not body:
        return {"status": "failed", "http": status, "suggestions": []}
    try:
        data = json.loads(body)
    except Exception:
        return {"status": "failed", "http": status, "why": "not JSON", "suggestions": []}
    sugg = data[1] if len(data) > 1 else []
    rel = {}
    if len(data) > 4 and isinstance(data[4], dict):
        rel = dict(zip(sugg, data[4].get("google:suggestrelevance") or []))
    return {"status": "measured", "http": status,
            "suggestions": [{"query": s, "suggest_relevance": rel.get(s)} for s in sugg]}


def trends_explore(keywords, geo, timeframe="now 7-d"):
    """Returns (status, {keyword: {mean_interest, peak_interest}}, {keyword: {related, rising}})."""
    req = {"comparisonItem": [{"keyword": k, "geo": geo, "time": timeframe} for k in keywords],
           "category": 0, "property": "youtube"}
    url = ("https://trends.google.com/trends/api/explore?hl=en-US&tz=120&req="
           + urllib.parse.quote(json.dumps(req, ensure_ascii=False)))
    status, body = get(url, tries=2, backoff=8)
    if status != 200 or not body:
        return status, {}, {}
    try:
        widgets = json.loads(body[body.find("{"):])["widgets"]
    except Exception:
        return status, {}, {}

    series, related = {}, {}
    ts = next((w for w in widgets if w["id"] == "TIMESERIES"), None)
    if ts:
        u = ("https://trends.google.com/trends/api/widgetdata/multiline?hl=en-US&tz=120&req="
             + urllib.parse.quote(json.dumps(ts["request"], ensure_ascii=False)) + "&token=" + ts["token"])
        st, b = get(u, tries=2, backoff=8)
        if st == 200 and b:
            try:
                tl = json.loads(b[b.find("{"):])["default"]["timelineData"]
                for i, k in enumerate(keywords):
                    vals = [p["value"][i] for p in tl if len(p.get("value", [])) > i]
                    if vals:
                        series[k] = {"mean_interest": round(sum(vals) / len(vals), 1),
                                     "peak_interest": max(vals), "points": len(vals),
                                     "last": vals[-1]}
            except Exception:
                pass

    for w in widgets:
        if not w["id"].startswith("RELATED_QUERIES"):
            continue
        try:
            idx = int(w["id"].split("_")[-1])
        except Exception:
            continue
        if idx >= len(keywords):
            continue
        u = ("https://trends.google.com/trends/api/widgetdata/relatedsearches?hl=en-US&tz=120&req="
             + urllib.parse.quote(json.dumps(w["request"], ensure_ascii=False)) + "&token=" + w["token"])
        st, b = get(u, tries=2, backoff=8)
        if st != 200 or not b:
            continue
        try:
            lists = json.loads(b[b.find("{"):])["default"]["rankedList"]
        except Exception:
            continue
        rec = {}
        for name, li in (("related", 0), ("rising", 1)):
            if li < len(lists):
                rec[name] = [{"query": x.get("query"), "value": x.get("value"),
                              "formatted": x.get("formattedValue")}
                             for x in lists[li].get("rankedKeyword", [])[:8]]
        related[keywords[idx]] = rec
    return status, series, related


def trends_rss(geo):
    status, body = get("https://trends.google.com/trending/rss?geo=" + geo, tries=2, backoff=4)
    if status != 200 or not body:
        return {"status": "failed", "http": status, "items": []}
    try:
        root = ET.fromstring(body)
    except Exception as e:
        return {"status": "failed", "why": "unparseable feed: %s" % e, "items": []}
    items = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        if title:
            items.append({"query": title,
                          "approx_traffic": it.findtext("{%s}approx_traffic" % NS_HT),
                          "pub_date": it.findtext("pubDate")})
    return {"status": "measured", "http": status, "items": items}


def main():
    ap = argparse.ArgumentParser(description="Pull today's search demand for a niche, with sources.")
    ap.add_argument("--out", required=True, help="dated JSON to write, e.g. signals/keywords/2026-12-16.json")
    ap.add_argument("--seeds", help='JSON: {"ar": [...], "en": [...]} seed terms')
    ap.add_argument("--niche", help='JSON: {"terms": [...], "exclude": [...]}')
    ap.add_argument("--seed", action="append", default=[], help="extra seed term (repeatable)")
    ap.add_argument("--geo", action="append", default=[], help="country code (repeatable)")
    ap.add_argument("--explore-max", type=int, default=10, help="candidates to test on Google Trends")
    ap.add_argument("--supplement", help="JSON of reads made by hand or in the browser "
                    '(see "reads" in SKILL.md): {"trends": {...}, "studio_research": {...}}')
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    seeds = {"ar": [], "en": []}
    if a.seeds:
        s = json.load(open(a.seeds, encoding="utf-8"))
        seeds["ar"], seeds["en"] = s.get("ar", []), s.get("en", [])
    for extra in a.seed:
        seeds["ar"].append(extra)
    if not (seeds["ar"] or seeds["en"]):
        sys.exit("no seeds: pass --seeds seeds.json or --seed TERM")

    niche, exclude = [], []
    if a.niche:
        n = json.load(open(a.niche, encoding="utf-8"))
        niche, exclude = n.get("terms", []), n.get("exclude", [])
    supp = json.load(open(a.supplement, encoding="utf-8")) if a.supplement else {}

    geos = a.geo or ["EG"]
    started = now_iso()
    sources, caveats = [], []

    # 1. autocomplete
    pairs = [("ar", "EG", s) for s in seeds["ar"]] + [("en", "US", s) for s in seeds["en"]]
    ac_rows, ac_status = [], {}
    for hl, gl, seed in pairs:
        r = autocomplete(seed, hl, gl)
        ac_status["%s/%s" % (hl, gl)] = r["status"]
        for s in r["suggestions"]:
            ac_rows.append({"seed": seed, "hl": hl, "gl": gl, **s})
        time.sleep(0.5)
    sources.append({
        "id": "youtube_autocomplete",
        "status": "measured" if "measured" in ac_status.values() else "failed",
        "endpoint": "suggestqueries.google.com/complete/search?client=chrome&ds=yt",
        "what_it_measures": "the queries Google's YouTube search box offers for a seed, in Google's own order, "
                            "with Google's suggestrelevance score for each",
        "what_it_does_not_measure": "how many times anything was searched; there is no volume here",
        "read_at": now_iso(), "requests": len(pairs), "per_lang_status": ac_status,
    })

    # 2. aggregate
    cand = {}
    for row in ac_rows:
        c = cand.setdefault(row["query"], {"query": row["query"], "autocomplete": []})
        c["autocomplete"].append({"seed": row["seed"], "lang": row["hl"], "geo": row["gl"],
                                  "suggest_relevance": row["suggest_relevance"]})
    for c in cand.values():
        rel = [x["suggest_relevance"] for x in c["autocomplete"] if x["suggest_relevance"] is not None]
        c["autocomplete_best"] = max(rel) if rel else None
        c["autocomplete_seeds"] = len({x["seed"] for x in c["autocomplete"]})

    # 3. Google Trends, YouTube Search property
    ranked = sorted(cand.values(), key=lambda c: (-(c["autocomplete_best"] or 0), -c["autocomplete_seeds"], c["query"]))
    probe = [c["query"] for c in ranked[:a.explore_max]]
    explore = {"status": "not_run", "geo": geos[0], "timeframe": "now 7-d", "property": "youtube", "batches": []}
    got_any = False
    for i in range(0, len(probe), 5):
        batch = probe[i:i + 5]
        st, series, related = trends_explore(batch, geos[0])
        explore["batches"].append({"keywords": batch, "http": st,
                                   "status": "measured" if series else "failed"})
        if series:
            got_any = True
            for k, v in series.items():
                cand[k]["trends"] = {"geo": geos[0], "timeframe": "now 7-d", "property": "youtube", **v}
            for k, v in related.items():
                cand[k].update(v)
        time.sleep(4)
    explore["status"] = "measured" if got_any else (
        "rate_limited" if any(b.get("http") == 429 for b in explore["batches"]) else "failed")
    explore["what_it_measures"] = ("relative interest 0-100 inside the compared set, plus related and rising "
                                   "queries, on the YouTube Search property")
    explore["what_it_does_not_measure"] = ("absolute search counts: 100 means the busiest term in this "
                                           "comparison, not a number of searches")
    explore["read_at"] = now_iso()
    sources.append({"id": "trends_explore_youtube", **explore})
    if explore["status"] != "measured":
        caveats.append("Google Trends explore returned no relative-interest data this run (HTTP %s). "
                       "Do not state a trend position from this file; read it in the cloud browser and pass "
                       "it back in with --supplement." % (explore["batches"][0].get("http") if explore["batches"] else "none"))

    # 4. reads made by hand or in the browser
    tr = supp.get("trends")
    if tr:
        merged = 0
        for row in tr.get("rows", []):
            q = row.get("query")
            if not q:
                continue
            c = cand.setdefault(q, {"query": q, "autocomplete": [], "autocomplete_best": None, "autocomplete_seeds": 0})
            c["trends"] = {"geo": tr.get("geo"), "timeframe": tr.get("timeframe"), "property": "youtube",
                           "mean_interest": row.get("mean_interest"), "peak_interest": row.get("peak_interest"),
                           "source_url": tr.get("source_url"), "read_at": tr.get("read_at")}
            if row.get("related"):
                c["related"] = row["related"]
            if row.get("rising"):
                c["rising"] = row["rising"]
            merged += 1
        sources.append({"id": "trends_browser_read", "status": "measured" if merged else "empty",
                        "source_url": tr.get("source_url"), "read_at": tr.get("read_at"),
                        "what_it_measures": tr.get("measures", "relative interest as the page showed it"),
                        "what_it_does_not_measure": "absolute search counts",
                        "rows_merged": merged})
    sr = supp.get("studio_research")
    if sr:
        sources.append({"id": "studio_research", "status": "measured" if sr.get("rows") else "empty",
                        "source_url": sr.get("source_url"), "read_at": sr.get("read_at"),
                        "what_it_measures": sr.get("measures", "outlier videos in this channel's niche for a query, "
                                                                 "with views and age"),
                        "what_it_does_not_measure": sr.get("not", "search volume; it ranks existing videos, "
                                                                  "not how many people search"),
                        "rows": sr.get("rows", [])})
    else:
        sources.append({"id": "studio_research", "status": "not_measured",
                        "why": "YouTube Studio > Research needs the channel owner's signed-in session. Read it in "
                               "the cloud browser and pass the result in with --supplement, or leave it unmeasured.",
                        "read_at": now_iso()})

    # 5. trending searches per country
    feeds = []
    for g in geos:
        r = trends_rss(g)
        r.update({"geo": g, "read_at": now_iso()})
        feeds.append(r)
        time.sleep(2)
    sources.append({"id": "trends_rss",
                    "status": "measured" if any(f["status"] == "measured" for f in feeds) else "failed",
                    "endpoint": "trends.google.com/trending/rss?geo=<country>",
                    "what_it_measures": "Google's own daily trending-search list per country, with Google's "
                                        "approximate traffic bucket",
                    "what_it_does_not_measure": "an exact count; Google labels the traffic approximate and this "
                                                "file repeats it as approximate",
                    "read_at": now_iso(), "feeds": feeds})

    # 6. niche flags and an ordinal ranking
    out = list(cand.values())
    for c in out:
        hits, bad = niche_flags(c["query"], niche, exclude)
        c["niche_terms"], c["off_niche_terms"] = hits, bad
        c["in_niche"] = (bool(hits) and not bad) if niche else None
    out.sort(key=lambda c: (0 if c["in_niche"] else 1,
                            -((c.get("trends") or {}).get("mean_interest") or 0),
                            -(c.get("autocomplete_best") or 0), c["query"]))
    for n, c in enumerate(out, 1):
        c["rank"] = n
        t = c.get("trends") or {}
        if t.get("mean_interest") is not None:
            c["rank_basis"] = ("Google Trends relative interest, mean %s over %s on the YouTube property (%s)%s; "
                               "tie-broken by Google's autocomplete score" %
                               (t["mean_interest"], t.get("timeframe"), t.get("geo") or "browser read",
                                ", read in the browser" if t.get("source_url") else ""))
        else:
            c["rank_basis"] = ("Google autocomplete only: best suggestrelevance %s from %d seed(s); no trend "
                               "measurement for this term this run" % (c.get("autocomplete_best"), c["autocomplete_seeds"]))

    doc = {
        "schema": "keyword-trends v1",
        "collected_at": started,
        "collected_by": "keyword-trends skill (pull.py)",
        "market": {"geos": geos, "seeds": seeds},
        "niche": {"terms": niche, "exclude": exclude},
        "sources": sources,
        "keywords": out,
        "keywords_in_niche": [c["query"] for c in out if c.get("in_niche")],
        "keywords_off_niche": [c["query"] for c in out if c.get("in_niche") is False],
        "caveats": caveats + [
            "Ranks are ordinal. Two terms can sit next to each other and differ by less than the measurement can see.",
            "A missing term proves nothing about volume: autocomplete only offers what Google chooses to offer.",
        ],
        "how_to_use": "Pick the topic from the top in-niche terms, then use the keyword exactly as it is spelled "
                      "here in the title, the hook and the caption. Cite this file and the source read_at in the brief.",
    }
    os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
    json.dump(doc, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if not a.quiet:
        print("wrote %s" % a.out)
        for s in sources:
            print("  source %-24s %s" % (s["id"], s["status"]))
        inn = sum(1 for c in out if c.get("in_niche"))
        print("  %d keywords, %d in niche, top 10:" % (len(out), inn))
        for c in out[:10]:
            t = c.get("trends") or {}
            print("   %2d. %-42s interest=%-6s auto=%-5s %s" % (
                c["rank"], c["query"][:42], t.get("mean_interest", "-"), c.get("autocomplete_best"),
                "niche" if c.get("in_niche") else "OFF"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
