#!/usr/bin/env python3
"""Break a spoken line into caption chunks that break on meaning, not on word count.

A chunk never ends on a word that leans forward (a preposition, conjunction, relative
pronoun, negation or a word carrying the sentence on), because that leaves the viewer
holding a dangling word. Preferred break points: after punctuation, before a leaning
word, and at 2-4 words. Solved with a small dynamic program over the line.
"""
import re

# words that must not sit at the end of a chunk: they lean on what follows
LEAN = {
    "و", "في", "من", "على", "عن", "إلى", "الى", "إن", "ان", "إنه", "انه", "اللي", "التي",
    "الذي", "عشان", "علشان", "بس", "مش", "قبل", "بعد", "لما", "مع", "زي", "غير", "بين",
    "كل", "أي", "اي", "حتى", "كمان", "برضه", "ده", "دي", "هو", "هي", "ما", "لا", "لأ",
    "أو", "او", "ثم", "لكن", "لأن", "لان", "عند", "عندك", "لحد", "ل", "ب", "ك",
}
PUNCT = ("؟", "!", ".", "،", ":", "؛", "…")


def _clean(w):
    return w.strip("".join(PUNCT) + '"')


def chunk_line(line, lo=2, hi=4, target=3):
    words = line.split()
    n = len(words)
    if n <= hi:
        return [line]
    INF = 1e9
    # cost[i] = best cost to cover words[0:i]
    cost = [INF] * (n + 1)
    back = [0] * (n + 1)
    cost[0] = 0.0
    for i in range(n):
        if cost[i] >= INF:
            continue
        for j in range(i + lo, min(n, i + hi) + 1):
            size = j - i
            c = cost[i] + abs(size - target) * 0.6
            last = words[j - 1]
            nxt = words[j] if j < n else None
            if _clean(last) in LEAN:
                c += 6.0                      # never dangle a leaning word
            if any(last.endswith(p) for p in PUNCT):
                c -= 2.5                      # punctuation is the best break
            if nxt is not None and _clean(nxt) in LEAN:
                c -= 1.2                      # break before a leaning word
            if j == n:
                c -= 0.5                      # a short last chunk is fine
            if c < cost[j]:
                cost[j] = c
                back[j] = i
    # rebuild
    cuts, j = [], n
    while j > 0:
        cuts.append((back[j], j))
        j = back[j]
    cuts.reverse()
    return [" ".join(words[a:b]) for a, b in cuts]


if __name__ == "__main__":
    tests = [
        "أهم مهارة في البيزنس؟ البيع.",
        "فكرة عظيمة مش عارفة تتباع، صفر.",
        "كل حاجة حواليك اتباعت لحد.",
        "البيع مش إقناع. البيع وضوح.",
        "اسأل عن المشكلة قبل ما تعرض الحل.",
        "البيع مهارة بتتعلم، مش موهبة بتتولد.",
        "فاكر إن المشكلة في السعر؟ لأ.",
        "اللي بيبيع صح بيخلي العميل يشتري نفسه.",
    ]
    for t in tests:
        print(t)
        for c in chunk_line(t):
            print("   |", c)
