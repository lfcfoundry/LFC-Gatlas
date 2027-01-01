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
fetch() {
  n=0; until git -C "$G" fetch -q --depth 1 --filter=blob:none origin "$1" && git -C "$G" checkout -q FETCH_HEAD; do n=$((n+1)); [ $n -lt 5 ] || exit 1; sleep 20; done
}
fetch "$C"
while read -r sum f; do
  mkdir -p "$S/$(dirname "$f")"
  cp "$G/testers/$f" "$S/$f"
done < "$R/release/$V.sha256"
(cd "$S" && sha256sum -c --quiet "$R/release/$V.sha256")
# Keep the files of the 3 newest other releases, so a page left open on one of them still loads.
# The release being published always wins: only files it does not have are added, and never the page.
for O in $(cd "$R/release" && ls *.from | sed 's/\.from$//' | grep -vx "$V" | sort | tail -3); do
  read -r C _ < "$R/release/$O.from"
  fetch "$C"
  while read -r sum f; do
    [ "$f" = united-states-map.html ] || [ -e "$S/$f" ] && continue
    mkdir -p "$S/$(dirname "$f")"
    cp "$G/testers/$f" "$S/$f"
    echo "$sum  $S/$f" | sha256sum -c --quiet
  done < "$R/release/$O.sha256"
  echo "kept $O"
done
rm -rf "$G"
cp "$S/united-states-map.html" "$S/t-united-states-map.html"
echo "laid $V over $BASE"
