# Lamis wardrobe

Constraint, stated by the owner and not negotiable: nice, chic and modest. Every look
covers her fully: long sleeves, high neckline, nothing tight or sheer, no shorts, no
swimwear. Chic comes from cut, fabric, colour and styling, never from skin.

## The check before any frame is used

If a look shows more than her face, neck, hands and forearms, it is rejected. Run that
check on the generated image, not on the prompt.

## Eight looks

| # | look | colour story | belongs in |
|---|------|--------------|-----------|
| 1 | business: white poplin shirt, black tailored trousers, sleeves rolled | white / black / gold | office, boardroom, whiteboard, headset call |
| 2 | business with blazer: same shirt under a charcoal blazer | charcoal / white | meetings, client pitch, mall counter |
| 3 | smart casual: fine cream knit, wide-leg beige trousers | cream / sand | kitchen, market, daytime errands |
| 4 | casual: white tee under an open denim shirt, olive chinos | denim / olive | street, travel, behind the scenes |
| 5 | evening: long black dress with long sleeves, high neck, gold hoops | black / gold | dinner, event, night city |
| 6 | sporty: long-sleeve zip top, wide track trousers, trainers | slate / white | walking, morning, outdoors |
| 7 | travel: camel trench over cream knit, dark trousers | camel / cream | airports, pyramids, sea |
| 8 | home: soft grey lounge set, long sleeves, high neck | grey | kitchen, reading, quiet scenes |

## Drift risk per look

- Looks 1-2: lowest risk, this is the canonical still's own wardrobe.
- Looks 3-8: the face holds, but the model will try to open a neckline or shorten a
  sleeve to make a look read as "chic". Check the neckline and sleeve length first.
- Look 5: evening reads as revealing by default in the model. Prompt long sleeves and a
  high neck explicitly and reject anything else.
- Look 6: sporty pulls toward leggings and short tops. Specify wide trousers and a long
  sleeve.

## Feed contrast

The look must separate from the place behind her and from any dark UI plate by at least
25% luma. Dark backgrounds take look 1 (white poplin), look 3 (cream knit) or look 7
(camel trench); never pair a dark look with a dark place.

## The costume brief, per beat, before generation

One line per beat, and it is a required field like the hook:

`beat N | garment + cut | colours | fabric | why it fits this film's idea | the place it belongs in`

Example: `beat 2 | wide-leg tailored trousers with a long-sleeve silk blouse, high round
neck, sleeves to the wrist | bone white with olive stitching | matte silk | the film is
about quiet confidence, not display | the market, daylight`

Two rules on top:
- Two consecutive films must not open in the same outfit. Check the previous film's beat 1
  before writing this one.
- A costume change inside a film only where the story turns. If the beat is not the turn,
  the outfit does not change.

The modest check stays exactly as it is, and it runs on the generated image, not on the
prompt: face, neck, hands and forearms only.
