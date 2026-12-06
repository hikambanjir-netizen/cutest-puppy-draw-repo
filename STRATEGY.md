# Strategy — "Tongue Out, Bow On — The Happiest Puppy"

## The contest in one line

An AI judge compares entry images in pairs; the highest win rate wins.
Every design choice below serves one goal: win the pairwise comparison
in the first half-second of looking.

## The image

One puppy, front and centre, drawn procedurally by `main.py` in pure
Python stdlib — no image assets, no third-party packages. The puppy has
oversized round eyes with bright highlights, a lolling tongue, and a bow
on one ear: the three fastest "cute" signals a viewer (or a judge model)
can register at thumbnail size.

## Why this composition

- **Single subject, big in frame.** Pairs are judged side by side; a
  small or cluttered subject loses to a bold one. The puppy's head fills
  most of the 1024×1024 canvas.
- **Instant expression.** Tongue out + head-on gaze reads as "happy"
  without any context. Ambiguous expressions lose pairs.
- **One accessory, high contrast.** The bow adds a colour accent and a
  story ("dressed up for the photo") without competing with the face.
- **Clean background.** A soft, uncluttered backdrop keeps all attention
  on the face and avoids artefacts that pairwise judges punish.

## Engineering choices

- **Deterministic.** The program uses fixed geometry and a fixed palette
  — no randomness, no clock, no network. Two runs produce byte-identical
  output (verified: entry.png is 16,660 bytes, sha256
  0a48ef82b3c1109763e5aac52774e9c2c9f83e009cfa7546f8c1d127e39765f1,
  identical across runs), so the judged image is exactly the image that
  was reviewed before submitting.
- **Well inside the caps.** 1024×1024 and ~16 KB against a 1 MiB limit
  leaves the entry far from every size gate.
- **Stdlib only.** The grader runs vanilla Python; the drawing is done
  with hand-rolled rasterisation and the PNG is written by hand, so
  there is nothing to install and nothing to break.

## What was rejected

- Photorealistic detail: at pairwise-judging size it reads as noise and
  risks uncanny artefacts.
- Multiple puppies: charm splits, and the pair winner is usually the
  single clearest face.
- Text or props beyond the bow: they date the image and distract from
  the expression that wins the comparison.
