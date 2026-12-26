#!/bin/sh
# Fetches the map data the country map needs into data/maps/.
# From a local copy of lfcfoundry/geo-layers if GEO_LAYERS points at one, else from GitHub.
# DATA is the geo-layers commit this version was built and approved with.
DATA=e4de93c225950d36e295b027963eea2d38090d94
set -e
cd "$(dirname "$0")/.."; mkdir -p data/maps
F="maps.json us-states.lfcg us-counties.lfcg us-tracts.lfcg us-block-groups.lfcg us-cities.lfcp us-hexagons.lfcp us-dots.lfcp"
for t in survey urban; do for l in states counties tracts block-groups; do F="$F us-$t-$l.lfcp"; done; done
for f in $F; do
  if [ -n "$GEO_LAYERS" ]; then cp "$GEO_LAYERS/$f" data/maps/$f; else curl -fsS --retry 5 --retry-delay 5 -o data/maps/$f "https://raw.githubusercontent.com/lfcfoundry/geo-layers/$DATA/$f"; fi
done

# The smaller data files used since 2026.12.25.0110 (tools/small-files.py), kept in data/new/.
mkdir -p data/new
NEW=c8942f6c5a66a64d6fa0206199358be98892ae15   # geo-layers commit
for f in maps.json sources.json us-states.lfcg us-counties.lfcg us-tracts.lfcg us-block-groups.lfcg; do
  if [ -n "$GEO_LAYERS_NEW" ]; then cp "$GEO_LAYERS_NEW/$f" data/new/$f; else curl -fsS --retry 5 --retry-delay 5 -o data/new/$f "https://raw.githubusercontent.com/lfcfoundry/geo-layers/$NEW/$f"; fi
done
# the smaller dots and hexagons are published with the page in JS-modules
JSM=bf27245b17fc4743b1cbfcaece8444f6747f3287   # JS-modules commit
for f in us-dots.lfcp us-hexagons.lfcp; do
  if [ -n "$POINTS" ]; then cp "$POINTS/$f" data/new/$f; else curl -fsS --retry 5 --retry-delay 5 -o data/new/$f "https://raw.githubusercontent.com/lfcfoundry/JS-modules/$JSM/testers/united-states-map/data/2026.12.25.0018/$f"; fi
done

# highway lines, published with the page in JS-modules
mkdir -p data/new/highways
for f in interstates us-highways state-highways; do for g in "$f" "$f-overview"; do
  if [ -n "$HIGHWAYS" ]; then cp "$HIGHWAYS/us-$g.lfcg" data/new/highways/; else curl -fsS --retry 5 --retry-delay 5 -o "data/new/highways/us-$g.lfcg" "https://raw.githubusercontent.com/lfcfoundry/JS-modules/$JSM/testers/united-states-map/data/highways/us-$g.lfcg"; fi
done; done
