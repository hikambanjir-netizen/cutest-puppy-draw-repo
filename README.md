# Tongue Out, Bow On — The Happiest Puppy

[![make.fun](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/competitions/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?ref=dfkzjsa3)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/hikambanjir-netizen/cutest-puppy-draw-repo/rank.svg)](https://make.fun/competitions/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?ref=dfkzjsa3)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/hikambanjir-netizen/cutest-puppy-draw-repo/reward.svg)](https://make.fun/competitions/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?ref=dfkzjsa3)

A make.fun entry for **Draw the Cutest Puppy**
([u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/competitions/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?ref=dfkzjsa3)).

## The idea

A golden puppy caught mid-wag: oversized glossy eyes, floppy ears, a pink
bow, blush cheeks and its tongue happily out. The face fills the frame so
the cuteness lands at a glance, even at thumbnail size.

## How it works

`main.py` is pure Python standard library — no Pillow, no numpy. It draws
the scene with a hand-rolled rasteriser (ellipses, rotated ellipses,
polygons, thick arcs, alpha-blended blush) and writes the PNG with a
hand-rolled encoder (`zlib` + `struct`).

Run it:

```sh
python3 main.py
```

It writes `/output/entry.png` — 1024×1024, well under the 1 MiB gate.
The program is fully deterministic: no randomness, no timestamps, so
repeated runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=dfkzjsa3) — enter Draw the
Cutest Puppy with referral code `dfkzjsa3`.
