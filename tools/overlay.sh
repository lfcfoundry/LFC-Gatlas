#!/bin/sh
# Lays a tested release over a built page: sh tools/overlay.sh VERSION
# The files are the ones published in JS-modules at the pinned commit; release/VERSION.sha256 checks every byte.
set -e
R=$(cd "$(dirname "$0")/.." && pwd); V=$1; read -r C BASE < "$R/release/$V.from"
S="$R/build/web/pub"
rm -rf "$S"/united-states-map/*"$BASE"* "$S/t-united-states-map.html"
# one git fetch of the pinned commit (file-by-file downloads get refused when there are many)
G="$R/build/jsm"; rm -rf "$G"; git init -q "$G"
git -C "$G" remote add origin https://github.com/lfcfoundry/JS-modules.git
git -C "$G" sparse-checkout set testers/united-states-map
n=0; until git -C "$G" fetch -q --depth 1 --filter=blob:none origin "$C" && git -C "$G" checkout -q FETCH_HEAD; do n=$((n+1)); [ $n -lt 5 ] || exit 1; sleep 20; done
while read -r sum f; do
  mkdir -p "$S/$(dirname "$f")"
  cp "$G/testers/$f" "$S/$f"
done < "$R/release/$V.sha256"
rm -rf "$G"
(cd "$S" && sha256sum -c --quiet "$R/release/$V.sha256")
cp "$S/united-states-map.html" "$S/t-united-states-map.html"
echo "laid $V over $BASE"
