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
  if [ -n "$GEO_LAYERS" ]; then cp "$GEO_LAYERS/$f" data/maps/$f; else curl -fsS -o data/maps/$f "https://raw.githubusercontent.com/lfcfoundry/geo-layers/$DATA/$f"; fi
done
