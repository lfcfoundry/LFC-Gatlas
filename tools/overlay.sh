#!/bin/sh
# Lays a tested release over a built page: sh tools/overlay.sh VERSION
# The files are the ones published in JS-modules at the pinned commit; release/VERSION.sha256 checks every byte.
set -e
R=$(cd "$(dirname "$0")/.." && pwd); V=$1; read -r C BASE < "$R/release/$V.from"
S="$R/build/web/pub"
rm -rf "$S"/united-states-map/*"$BASE"* "$S/t-united-states-map.html"
while read -r sum f; do
  mkdir -p "$S/$(dirname "$f")"
  curl -fsS --retry 3 -o "$S/$f" "https://raw.githubusercontent.com/lfcfoundry/JS-modules/$C/testers/$f"
done < "$R/release/$V.sha256"
(cd "$S" && sha256sum -c --quiet "$R/release/$V.sha256")
cp "$S/united-states-map.html" "$S/t-united-states-map.html"
echo "laid $V over $BASE"
