# Notes for Codex

## What LFC-Gatlas is
Browser maps of the United States: states, counties, tracts, block groups, census blocks and hexbins, with several looks and layers, a "Your data" panel and Animate, read from plain LFCP-geo files with no server. `README.md` covers building, `CLAUDE.md` the working rules.

## How this repo is built (as of 2026.12.26.0914)
- `PUBLIC_VERSION` names the published version. `release/<version>.from` gives a JS-modules commit and a base version; `release/<version>.sha256` lists the exact files.
- `tools/build.sh` builds the base version from `src/`, then `tools/overlay.sh` lays the released files over it and checks every byte.
- So the newest map code is NOT all in `src/`. Read the released files in JS-modules (`testers/united-states-map*`) to audit what is live.

## Where help is wanted
- Longest pauses while zooming are still far above 33 ms; no proven gain in 0012.
- Dragging with census blocks on screen is slow in test Firefox (about 36 FPS at 8.7 miles wide, measured for 2309).
- Zooming with the Styles look got slower in versions 1913 to 2309.
- Bring the newer code back into `src/` as readable source.
- The 0914 loading repairs are only in the released files, not yet in `src/`.
- The test tools still expect browsers at fixed paths (`tools/browsers.cjs`).

## How to hand work back
Work on a branch and open a pull request; do not push to `main`.
