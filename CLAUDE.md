# Claude project notes

- Product name: LFC-Gatlas. File format name: LFCP-geo. Published page addresses do not change without the owner's OK.
- `build/web/pub/.../map-zoom-*.js` is generated. Edit `src/zoom/`, never the output. `tools/build.sh` must stay reproducible: same VERSION, same bytes.
- Speed and pictures are judged only in the three test browsers (`tools/browsers.cjs` has their paths). Film zooms and look at them at laptop and phone size; an FPS number alone does not show what a person feels.
- Test tools need the server (`node tools/serve.cjs`) and `/tmp/geo/` for Firefox profiles. `tools/hexbake.cjs` runs from `build/` and its output goes to `data/hexagons/`; rebuild those files whenever block data or hexagon widths change.
- Never ask the graphics side a question that needs an answer (`getError`, `readPixels`) while the map moves.
- Never write the owner's real name. Write "Requested by the owner". American English.
- Publishing: changing `PUBLIC_VERSION` on `main` publishes the page. Change it only after the owner approves that version.
