# How to read the map files (LFCP-geo), reader of 2026.12.24
Trial: the layout will still change. Files are in ../ready-maps/ (.lfcg). Reader: geo2.js + geo2.wasm, no other parts.

    await Geo.start(await WebAssembly.compileStreaming(fetch('geo2.wasm')));
    const G = await Geo.open({size, get: async (from, to) => Uint8Array}, {head: 4096});  // whole file in memory: {head: size}
    const v = await G.view([west,south,east,north].map(x => x*1e6), pixelsPerDegree);     // no arguments = everything, exact

## Smaller block files are coming: take this reader first (new 1:28 PM Detroit (Thu Dec 24))
- Take geo2.js and geo2.wasm together. They open every file that is live today, and also the smaller census block files (777 MB instead of 891) that are ready but not live yet.
- Nothing changes in how you call it. Pass {wait: true} to Geo.start, or start the reader early: the background helpers open the smaller files, and without them the page does that work itself and is slower.
- Readers from before this one say "damaged part" on the smaller files. Do not mix an old geo2.js with a new geo2.wasm.
- The reader from before is kept in ../tight-2026.12.24/geo2-before.js and .wasm.

## Fewer round trips, for phones (new 10:16 AM, 2026.12.24)
A first picture used to need 5 answers in a row from the server, now 2. Same places and numbers. All three are optional and change no file.
- `Geo.open(src, {head: 16384, index: [from, bytes]})`: the index travels together with the first read. `G.index` gives the two numbers of any map; us-blocks/us-blocks.json already lists them per state.
- `G.view(box, ppd, {numbers: true})`: the values beside the shapes come in the same trip, so `G.rows(v.place, [...])` right after needs none.
- `G.view(box, ppd, {rush: true})`: whole pieces in one trip instead of two. Fetches 17 to 47% more bytes than before in our 6 test views. Good on a phone, not needed for files already in memory.

## Helpers (new 1:45 AM, 2026.12.24)
- `Geo.start(module)` now also starts up to 4 background helpers (one set for the whole page, shared by all files). Big views split their work among them; small views run in place. Results are identical.
- Turn off with `Geo.start(module, {helpers: 0})`. The page needs `worker-src blob:` in its security policy; without it, or with 2 or fewer processor threads, everything runs in place by itself.
- If you will call `Geo.outlines(v)` on a big view, say so: `G.view(box, ppd, {outlines: true})`.

## Layers
- `G.layers`: the coarser layers inside this file, with name, the finest pixelsPerDegree they are drawn for, and size in bytes. `await G.layer('zip')` gives a full map of its own: view, rows, column, columns all work on it. The file itself is the finest layer.
- Small layers: open with `G.layer(name, {head: 65536})` so nearly everything comes in the first read.
- `G.overviews`, `G.overview(name)`: small outlines without a table, in the single-level files.

## A view
- `xy` whole numbers, longitude and latitude in millionths of a degree. `start`: where each line begins, counted in points.
- `place`: row in the table. `names`: label text. `label`: x, y and radius of the best label spot, 3 numbers per place. `area`: square kilometers (within about 0.03%). `box`: west, south, east, north per place, never too small.
- `side`: 2 per line, the place on each side (-1 = none). `rank`: 0 inner border, u+1 = the topmost upper layer that changes there, 15 = edge of the map, +16 = cut at 180 degrees.
- `union[i]`: name, keys and `of` (which one each place belongs to, -1 = none).
- `polys`, `rings`, `ringLines`, `refs` (line number * 2, plus 1 when backwards). Draw borders: each line once. Fill: walk refs, or `Geo.outlines(v)` for every outline spelled out.
- Lines outside the view are straight between their true ends, so fills stay right inside the view.
- The arrays belong to the reader and are good until the next view. `G.view(box, ppd, {keep: true, outlines: true})` hands out copies you can store.
- Same box + same `G.step(ppd)` = same result, always. Use those two as the name in your cache.
- Views wait for each other, so overlapping calls are safe. `{signal}` from an AbortController stops one that is no longer needed (error name AbortError).
- What was read is remembered (32 MB, change with `{keep: bytes}` in Geo.open), so moving around does not fetch the same bytes twice.

## Quick drawing (new, 2026.12.24)
    const g = Geo.paths(v, colorOf, {x: west, y: north, sx: pixelsPerDegree * Math.cos(middleLatitude * Math.PI / 180), sy: pixelsPerDegree, w: 1200, h: 800});
    g.fills.forEach((p, i) => { if (p) { ctx.fillStyle = colors[i]; ctx.fill(p, 'evenodd') } });  ctx.stroke(g.borders);
- `colorOf`: a small whole number per place in the view, negative = leave out. Neighbors of one color become one shape and places off the picture (w, h) are skipped, so drawing takes less than half the time on many views.
- `rank: 1` in the third argument draws only borders of upper layers (such as state lines). A fourth argument makes the path, for anything with moveTo and lineTo.
- Fill with 'evenodd'. Draw `borders` over the fills; for a map without borders, stroke each fill with its own color to hide hairlines.
- x and y scale are plain degrees, so for another projection pass a path maker that converts in moveTo and lineTo.

## The table
- `await G.rows(Array.from(v.place), ['NAME','PEOPLE'])`: only the rows in view, reading only the pieces that hold them.
- `await G.column('PEOPLE')`: a whole column. Codes stay text with their leading zeros.
- `G.columns.PEOPLE`: min, max, blank, sum, middle, and ready color breaks equal5, equal7, natural5. No reading needed.
- After a view, `G.rows` for the places seen uses numbers stored beside the shapes when `G.near` names those columns.
- `G.about`: layer, id column, code year, source, license, and per column name, unit, kind, year and its margin column (`_MOE`).
- `v.groups`: `start` and `box` for each block of about 200 neighbor places, to skip what is off screen.

## Groups by number (new, 2026.12.24)
- `G.groups`: `start` and `box` of every group in the file, ready at opening with no shape read. Group g holds places start[g] up to start[g+1] in the file's own order of neighbors (`G.position(row)` gives that order for a row already seen), not in table order.
- `G.view(null, pixelsPerDegree, {groups: [12, 13, 14]})` gives those groups with every outline complete at that detail. Neighbor groups they touch come along, because each border is kept once and may belong to the neighbor. `v.groups.id` names each group in the result and `v.groups.asked` is 1 for the ones you asked for.

## Dots and hexagons (us-dots, pa-dots-codes, us-hexagons)
    const P = await Geo.openPoints({size, get}, {head: 16384});
    const d = await P.view(box, {band, only, columns: ['PEOPLE'], signal});   // d.points, d.xy, d.row, d.columns, d.code(n)
- Hexagon file: band = hexagon size (3 to 8) with `only: true`. `d.h3()` gives the H3 codes; `Geo.h3(d, size)` makes them from dots.

- City names (us-cities.lfcp): `P.view(box, {band: 1})` for the whole country, up to 7 for a city; `d.names`, `d.columns.PEOPLE`. Bands go by distance to the nearest bigger place, so names thin out evenly.
- Rivers and roads are line files: `v.xy` and `v.start`, one line each. IMPORTANCE helps pick which to draw far out.

## Links (us-commuting-county, -zip, -tract)
    const L = await Geo.openLinks({size, get}, {head: 16384});
    const t = await L.to('19103');     // who works there: t.row, t.count. L.from(id) = where its people work
- `L.ids[row]` = the code, `L.rowOf(id)`, `L.leaving`, `L.arriving` = totals per place. `L.about.missing` names the areas with no data.
- Data: LODES 8, 2024 except Alaska 2016 and Michigan 2021. No territories.

## Many years (new, 2026.12.24): us-county-years, us-tract-years, pa-block-years
    const Y = await Geo.openYears({size, get}, {map: G});        // G = the map these values were made for; leave map out for any other
    const d = await Y.rows(v.place, ['PEOPLE'], {times: [2010, 2025]});   // leave times out for every year
    d.PEOPLE[t * v.place.length + i]                              // year number t, place i; NaN = blank
    const p = await Y.place('42101', ['PEOPLE']);                 // one place, p.times and p.PEOPLE, for a line chart
- `Y.times`, `Y.columns.PEOPLE`: unit, kind, and per year sum, min, max, blank. `equal5`, `equal7`, `over0` are color breaks shared by all years, so a color means the same in every year.
- For every place in table order pass null: `Y.rows(null, ['PEOPLE'], {times: [2025]})`. It is quicker than a list of all rows.
- Text columns come back as text. `{codes: true}` gives word numbers for coloring, `await Y.words('KIND')` the list, `Y.columns.KIND.top` the 20 most common as [word, count, number] for a legend.
- One county (or any run of codes) out of a state: `await Y.range(42101e10, 42102e10, ['WORKERS'])` gives the values plus `code` and `place` for each, without reading the other counties.
- Big years files (1,000,000 or more place-years, over 4 years) are laid out so one year of a whole state, one county over all years and one place are each a few short reads. `GeoMake.years` decides by itself; nothing to set.
- Layout changed again 2026.12.24 3:54 AM (the 3:38 AM files with a second quick copy are gone): take geo2.js, geo2.wasm, geo-make.js and pa-block-years.lfcp together. The county and tract years files did not change.
- `Y.about.breaks` and `Y.about.notes`: where years should not be compared. Please show them.
- Made for: us-counties.lfcg, us-tracts.lfcg, pennsylvania-layers.lfcg (blocks). For us-counties-full.lfcg check that its rows have the same codes (`Y.codes()`). `Y.codes()` gives plain numbers, so put leading zeros back before matching: `String(n).padStart(5, '0')` for counties.
- The first time a view asks, all years of its places come along, so playing through the years needs no more reading.

## Many layers in one file (new, 2026.12.24): usa-in-one
    G.parts                                        // [{name: 'cities', kind: 'dots', bytes}, ...]
    const cities = await G.part('cities');         // opens like its own file: kind map -> view, dots -> view, links -> from/to, years -> rows
    const jobs = await G.part('commuting'), on = await jobs.onMap();   // on[link place] = row in this map's table, -1 = not on it
- Opening the file reads none of the layers; each reads only what it needs when you use it. Drawing 6 layers from one file takes the same time as from 6 files.
- Any map, dots, links or years file of ours can be put in, replaced or taken out in the browser:

    const r = await Geo.addPart({size, get}, 'jobs by year', fileBytes);   // null instead of bytes removes it
    const r = await Geo.addPart({size, get}, [['cities', a], ['lakes', b], ['old layer', null]]);   // several at once
    const file = new Blob([...r.head, mapBlob.slice(...r.body), ...r.tail]);
- Shapes and tables are copied untouched; the same name replaces.
- The disputed layer has HELD_BY, CLAIMED_BY and NOTE for each area. SHAPE says when it is only a mark (Machias Seal Island), not the outline.

## Your own table as a layer, made in the browser (geo-make.js, needs geo2.wasm and zstd-full.wasm)

    GeoMake.start(geoModule, zstdModule);                      // once, compiled modules. Up to 4 background helpers
    const m = GeoJoin.match(ix, table, {code: ['STATE', 'COUNTY']});
    const t = GeoMake.table(G, m, table, {columns: [{name: 'PEOPLE', unit: 'people', kind: 'count', from: {2020: 'POP2020', 2021: 'POP2021'}}]});
    // long tables: GeoMake.table(G, m, table, {year: 'YEAR', columns: [{name: 'PEOPLE', from: 'POP', kind: 'count'}]})
    const bytes = await GeoMake.years({map: G, ids, ...t, about: {source: '...'}, progress: x => {}, signal});
    const p = await Geo.addPart(src, 'my layer', bytes);       // or keep bytes as a file: Geo.openYears

- `ids` = the map's code column. Codes must be whole numbers and unlike each other.
- Text columns work too: `kind: 'text'`, or leave kind out and it is chosen by looking (codes with a zero in front stay text). An empty cell is blank (null).
- One time is fine too: `times: [2025]`. `kind: 'count'` stores sums; use 'rate', 'median' or 'number' for the rest.
- Two rows for one place and time stop the job, unless a column says `repeat: 'add'` or `'last'`. `t.notNumbers`, `t.repeated`, `t.notPlaced` count what was left out: show them.
- Decimals up to 9 places are stored as whole numbers, anything longer keeps every bit.
- `level`: 6 is the default, 19 is smaller and slower. `GeoMake.stop()` ends the helpers.

## Color a map with survey, jobs or pay numbers
    const G = await Geo.open(src('us-tracts.lfcg')), Y = await Geo.openYears(src('us-survey-tracts.lfcp'), {map: G});
    const v = await G.view(box, pixelsPerDegree);
    const {INCOME} = await Y.rows(v.place, ['INCOME']);          // same order as v.place, NaN where nothing is published
    const breaks = Y.columns.INCOME.equal7;                       // 6 numbers, 7 colors
Only the blocks on screen are read. Names and units are in `Y.columns.INCOME`, the source and notes in `Y.about`. Show `Y.about.source` under the map.
On maps whose codes have letters (`Y.about.codes`) use row numbers, as above, not codes.

## Boxes over the date line, and bad boxes (reader of 2026.12.24, 3:54 PM)
- West greater than east means the box crosses the date line, on `G.view` and on `P.view` for points: `[179e6, 51e6, -178e6, 53e6]` is the end of the Aleutian Islands. Earlier readers returned almost nothing for such a box.
- A box with a missing or non-number side now stops with "a box needs four numbers". Earlier readers returned an empty map without a word.
- A place that only touches the edge of the box counts as inside.
- For credits and checksums use sources.json on geo-layers and geo-blocks.

## Smaller files (reader saved 6:55 PM Detroit (Thu Dec 24))
- This geo2.js + geo2.wasm (always both together) opens every file that is live today and the new smaller ones: 56 census block files and 80 area files. Calls are the same.
- Older readers stop with "damaged part" on the new files. Readers of 2026.12.24 before this one do too, because the check for damaged border points changed.
- The new files go live only after the public map page carries this pair.
