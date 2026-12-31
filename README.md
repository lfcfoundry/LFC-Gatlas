# LFC-Gatlas

Fast, good-looking maps of the United States in the browser, from the whole country down to neighborhoods.
One page draws counts and survey figures on states, counties, tracts, block groups and hexbins, with several looks, calm place names and no server behind it.
Map files use the LFCP-geo format and are read piece by piece.
Zoomed in close, the map shows census blocks, loaded online as needed.

Live page: https://lfcfoundry.github.io/LFC-Gatlas/united-states-map.html (also at https://lfcfoundry.github.io/JS-modules/testers/united-states-map.html)

Download to open from a folder: https://lfcfoundry.github.io/LFC-Gatlas/download.html

## Why it exists

Web maps usually need a tile server, a large library, or both. These maps are plain files on any web host, and the page fetches only what is on screen.

## Build

Needs Python 3, Node and curl.

```sh
sh tools/get-data.sh      # once: map data from lfcfoundry/geo-layers
sh tools/build.sh         # -> build/web/pub/united-states-map.html
node tools/serve.cjs      # then open http://localhost:8124/pub/united-states-map.html
```

Building the version in `PUBLIC_VERSION` gives a page identical, byte for byte, to the one packed for release under that number. Changing that file on `main` publishes the page.

## What is where

- `src/map/` the page and its parts
- `src/zoom/` the drawing and zoom code: `base.js` plus numbered changes in `patches/`
- `src/styles/` the looks
- `src/reader/` the map file reader, C source and `build.sh` for the WebAssembly (rebuild is byte-identical)
- `data/hexagons/` ready-made coarse hexbins
- `src/baked/` ready-made files: the first picture (made by running the page in Firefox; redo it when the opening view or data changes) and the city lights
- `src/extra/` highways and the City lights look
- `src/own-data/` the "Your data" panel (paste your own table); `src/own-data-source/` C source of its file reader
- `src/steps/` the newest patches and files (looks, Animate), applied last by `tools/build.sh`
- `release/` from 2026.12.25.1629: the exact tested files, fetched from JS-modules at a fixed commit and checked byte for byte (their readable source is kept there and in the map modules)
- `tools/`, `test/` build, serve and browser checks

Map layers live in [geo-layers](https://github.com/lfcfoundry/geo-layers), census blocks in [geo-blocks](https://github.com/lfcfoundry/geo-blocks).

MIT License. Outside code and data: [THIRD-PARTY.md](THIRD-PARTY.md).
