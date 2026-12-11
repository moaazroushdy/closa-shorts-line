# Motion vocabulary

A still frame is refused. Inside every beat the picture must move, and the movement must
be in the figure, not only in the caption.

## Per beat, always on

- Slow push: 1.030 to 1.070 scale across the beat.
- Breathing sway: vertical 5 px at 0.18 Hz, horizontal 3 px at 0.11 Hz, continuous
  across cuts so it does not restart and jitter.
- A 5.5% punch on the first 0.2 s of each beat, decaying, so the cut is a visible event
  in the picture and not only a change of caption.

## Gesture set, one per beat

neutral hands on the desk / index finger up making a point / both palms open offering an
idea / hands clasped explaining / flat palm out stopping the viewer / open and certain.
The gesture changes at the cut; the face does not.

## What the reference does that we cannot

The reference is generated video, so the figure moves continuously and the mouth matches
the voice. We have no video model: motion is procedural and the mouth does not lip-sync.
That is the one gap a video model would close.

## lamis_v2 additions

- **Three virtual cameras from one 2K still, no extra generation:** CAM_A medium (1.02),
  CAM_B punch-in (1.20, eye line), CAM_C hands/prop insert (1.55, lower third). Never two
  consecutive beats on the same camera.
- **Picture reset at least every 2.5 s:** a beat longer than 2.5 s is split into camera
  windows, so the frame changes even when the still does not.
- **Kinetic captions:** 2-4 word chunks, 3-frame pop from 1.07 to 1.00 on each chunk,
  one gold turn word per chunk, soft dark pill behind the text so contrast never depends
  on what is behind her. Measured 17.3:1 on the encoded frame.
- **Soft lower scrim** from y=1000 to the bottom instead of an opaque band, so the still
  stays full-bleed.
