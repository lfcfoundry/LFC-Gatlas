# Notes for Codex

## What LFC-Gatlas is
Browser maps of the United States: states, counties, tracts, block groups and hexagons, with several looks and calm place names, read from plain LFCP-geo files with no server. `README.md` covers building, `CLAUDE.md` the working rules.

## Where help is wanted (as of version 2026.12.24.1924)
- Firefox pauses while zooming with the Atlas look; cause not proven.
- The start of the Gravity zoom can draw millions of corners in one picture; split that work up.
- Zooming out, tracts turn into counties in one step, and a county briefly shows a tract's figure.
- "Getting the test ready" takes about 4 seconds.
- The test tools still expect browsers at fixed paths (`tools/browsers.cjs`).

## How to hand work back
Work on a branch and open a pull request; do not push to `main`.
