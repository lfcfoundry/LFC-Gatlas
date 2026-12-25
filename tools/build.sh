#!/bin/sh
# Builds the public United States map page: sh tools/build.sh [VERSION] -> build/web/pub/
# Run tools/get-data.sh once first. NOMELT=1 leaves out the melt between levels, NOCALM=1 the calm names.
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
V=${1:-$(TZ=America/Detroit date +%Y.%m.%d.%H%M)}
[ -f "$R/data/maps/maps.json" ] || { echo "no data: run sh tools/get-data.sh first"; exit 1; }
# a version listed in release/ is built from its base version, then overlaid with its tested files
if [ -f "$R/release/$V.from" ]; then read -r C BASE < "$R/release/$V.from"; sh "$0" "$BASE" && exec sh "$R/tools/overlay.sh" "$V"; exit 1; fi
B="$R/build"; rm -rf "$B"; mkdir -p "$B/web/us" "$B/web/styles" "$B/web/geo/maps"
cp -r "$R"/src/map/. "$B/web/us/"
cp "$R"/src/styles/map-styles.js "$R"/src/styles/earcut.min.js "$B/web/styles/"
cp "$R"/src/styles/earcut-LICENSE.txt "$B/"
cp "$R"/src/reader/geo2.js "$R"/src/reader/geo2.wasm "$B/web/geo/"
cp "$R"/data/maps/* "$R"/data/hexagons/*.bin "$B/web/geo/maps/"
cd "$B"; P="$R/src/zoom/patches"; OUT=web/us/map-zoom.js
# the drawing code is base.js with numbered changes applied in this order
python3 "$P/px1.py" "$R/src/zoom/base.js" $OUT
for p in px3 px4 px5 px6 px7 px9 px10 px11 px12 px13 pxl pxs pxw px14 px15 px16 px17; do
  [ $p != px9 ] || python3 "$P/px8.py" $OUT
  python3 "$P/$p.py" $OUT
done
if [ -z "$NOMELT" ]; then python3 "$P/pxf.py" $OUT; python3 "$P/px18.py" $OUT; fi
python3 "$P/pxg.py" $OUT
node --check $OUT
python3 "$R/tools/pack.py" "$V"
[ -n "$NOCALM" ] || python3 "$R/src/zoom/calmpatch.py" web/pub web/pub "$V"
# later changes are written against the packed page, so they run after the calm names are in
F=web/pub/united-states-map
for p in px21 px22 px23 pxo px24 px25 px26 px27 px28 px29 px30 pxq pxq2 px31 px32 pxshare px33 px34 px35 px36 pxu pxn pxs2 pxsa pxsb pxsc px41 px44; do python3 "$P/$p.py" "$F/map-zoom-$V.js"; done
python3 "$P/px45.py" "$F/map-layers-$V.js"
python3 "$P/px46.py" "$F/map-layers-$V.js"
python3 "$P/pxr.py" "$F/map-zoom-$V.js" "$F/map-layers-$V.js"
python3 "$P/pxv.py" web/pub/united-states-map.html "$F/map-zoom-$V.js" "$F/map-looks-$V.js" "$F/map-measure-$V.js"
python3 "$P/pxg2.py" "$F/map-ground-$V.js"
for f in "$F"/*.js; do node --check "$f"; done
node --check "$F/map-layers-$V.js"
node --check "web/pub/united-states-map/map-zoom-$V.js"
python3 "$P/pxe.py" "$F/map-zoom-$V.js"
# smaller data files, then the quicker opening with its ready-made first picture
python3 "$R/tools/small-files.py" web/pub/united-states-map.html web/pub/united-states-map/data
python3 "$P/px50.py" "$F/map-zoom-$V.js"
node --check "$F/map-zoom-$V.js"
python3 "$P/pto.py" web/pub/united-states-map.html "$V"
cp "$R/src/baked/us-opening.bin" "$F/us-opening-$V.bin"
cp "$R/src/baked/us-first-cities.json" "$F/us-first-cities-$V.json"
# highways, then the City lights and Landscape looks
cp "$R/src/extra/map-roads.js" "$F/map-roads-$V.js"
python3 "$P/pxroads.py" web/pub "$V"
python3 "$P/px47.py" "$F/map-zoom-$V.js" "$F/map-roads-$V.js"
cp "$R/src/extra/map-lights.js" "$F/map-lights-$V.js"
cp "$R/src/baked/us-lights.bin" "$F/us-lights-$V.bin"
python3 "$P/pxlooks.py" web/pub "$V"
python3 "$P/pxlayer.py" web/pub
python3 "$P/px48.py" "$F/map-zoom-$V.js"
python3 "$P/pxm.py" "$F/map-zoom-$V.js"
python3 "$P/px52.py" "$F/map-zoom-$V.js"
python3 "$P/px49.py" web/pub/united-states-map.html
# census blocks on close up, then calmer place names
python3 "$P/pg1.py" web/pub "$V"
python3 "$P/pg2.py" web/pub "$V"
python3 "$P/exb.py" web/pub "$V"
python3 "$P/calm-names-a.py" "$F/map-zoom-$V.js"
python3 "$P/calm-names-b.py" "$F/map-zoom-$V.js"
# the "Your data" panel
python3 "$P/pxown.py" web/pub "$V"
# later steps, kept as they were written (their shared-folder paths point at src/steps): five looks, faster Hexagons, border table limit, Animate
rm -rf steps; cp -r "$R/src/steps" steps; grep -rl /mnt/project-files steps | xargs -r sed -i "s|/mnt/project-files|$PWD/steps|g"
for s in pxlooks5 pxhexfast pg1c pxanim; do python3 "steps/maps-module/redraw-2026.12.24/$s.py" web/pub "$V"; done
for f in "$F"/*.js; do node --check "$f"; done
mkdir -p "$F/data/highways"; cp "$R"/data/new/highways/*.lfcg "$F/data/highways/"
# a test copy: the automatic-browser flag off
sed -e 's|<script src|<script>Object.defineProperty(Navigator.prototype,"webdriver",{get:()=>false})</script><script src|' web/pub/united-states-map.html > web/pub/t-united-states-map.html
echo "built $V in $B/web/pub"
