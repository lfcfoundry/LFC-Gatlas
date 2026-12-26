# Claude handoff: LFC-Gatlas source review

**Requested by the owner.** Please validate these findings, reproduce the user-visible defects in the supported browsers where applicable, and prepare focused fixes on a separate branch. This handoff reports review findings; it contains no product-code changes.

## Review basis

- Gatlas `main` at `8732689` (`2026.12.26.0130`).
- Release `2026.12.26.0130` pins the JS-modules overlay at `754595c445636798db8b09b8116fb546a7246d4` and base version `2026.12.25.1353`.
- Read-only static review of Gatlas source and the pinned release artifacts. No build, tests, browser reproduction, or benchmarks were run. Treat performance items as source-based risks until measured.
- Gatlas has no repo-scoped Prowl endpoint; review navigation used direct, bounded source reads.

## Findings to validate and address

### 1. High: imported table values reach tooltip `innerHTML` unescaped

The “Your data” path keeps category labels and column names from imported CSV/JSON. `gatlas-data.js` passes the raw `name` and `say` callback into the active figure; for category data, `say(v)` returns the imported label directly. The map tooltip interpolates `f.say(p.value)` and `f.name` into HTML and assigns it to `innerHTML`.

Evidence:

- `src/own-data/own-data-panel.js:40-44` creates category labels and passes the column name to `opt.paint`.
- `src/own-data/gatlas-data.js:20-26` returns category labels directly from `say` and sets the figure name.
- `src/map/us.html:58` interpolates both values into the tooltip HTML.

Impact: a crafted table can cause DOM injection, including event-handler execution, after a user imports it, shows the data, and hovers a matching feature. Other tooltip fields appear escaped; these two inputs are not.

Suggested fix: build tooltip content with DOM nodes and `textContent`, or escape every untrusted value at this final HTML sink. Cover both a category label and a column name in a local fixture. Do not rely on escaping only inside `say`, since `name` is independently interpolated.

### 2. High: map startup can remain pending forever after initial cell or worker failure

`get()` changes a failed cell to state `9` and reports the error, but `openZoomMap()` resolves only after every initial cell reaches state `3` and has nonzero alpha. A failed initial cell cannot satisfy that condition. In addition, the core workers have `onmessage` handling but no `onerror`/`onmessageerror` handler to reject their outstanding jobs.

Evidence: `src/zoom/base.js:80-89`, `src/zoom/base.js:137`, `src/zoom/base.js:384`.

Suggested fix: reject or explicitly resolve startup with a visible error when any required initial cell fails; attach worker failure handlers that reject affected jobs and release queue state. Decide whether failed cells can be retried, rather than leaving state `9` permanent. Reproduce with a missing/corrupt initial cell and a worker failure in a local test build.

### 3. Medium: one-class custom data creates a NaN color ramp

`OwnData.breaks()` returns `[]` when all numeric values are tied. A one-category field also produces no breaks. `colorsFor()` then has one output ramp entry and computes `i / (n - 1)`, which is `0 / 0`; the interpolated channels become `NaN`. `gatlas-data.js` duplicates a one-color palette, but this does not fix the denominator. Pixel conversion can consequently yield invalid/black map colors.

Evidence: `src/own-data/own-data.js:45-47`, `src/own-data/own-data-panel.js:40-43`, `src/own-data/gatlas-data.js:22-26`, `src/zoom/base.js:135-136`.

Related case: `src/map/map-layers.js:27-30` also uses the final breakpoint to calculate hex size. Empty `o.breaks` makes that size calculation non-finite. Handle the one-class case in both paths and add fixtures for all-equal numeric values and one category.

### 4. Medium: duplicate CSV headers can overwrite a column silently

The disambiguation is based on duplicate counts of each original header, but does not check whether a generated suffix already exists as another original header. For example, `A,A,A 2` becomes `A,A 2,A 2`. The latter entries then share one `cols` key; initialization replaces the earlier array and row assignment overwrites data.

Evidence: `src/own-data/own-data.js:17-19`.

Suggested fix: generate unique names against a set containing all original headers and all names already assigned. Add a regression case with generated-name collisions and verify every field remains independently selectable.

### 5. Medium: documented `NOCALM=1` build option fails later in the build

`tools/build.sh` says `NOCALM=1` leaves out calm names and skips `calmpatch.py`, but still runs `calm-names-a.py` and `calm-names-b.py`. The first of those requires the `calmSet` anchor that the skipped patch supplies; its assertion therefore aborts the build.

Evidence: `tools/build.sh:3`, `tools/build.sh:27`, `tools/build.sh:59-64`; `src/zoom/patches/calm-names-a.py:9-12`.

Suggested fix: make the calm-name patch steps conditional on calm patching, or revise the option contract if disabling calm names is no longer supported. Validate both default and `NOCALM=1` build paths.

### 6. Medium: hover processing does repeated full-cell scans, allocations, and sorting

For each mouse pointer event, `hit()` can scan every feature in each eligible cell and test its triangles. On a hit, `place()` scans the cell’s values to compute rank, allocates and sorts the full values array for `all`, and resolves the parent. `tell()` invokes the tooltip callback on every event, even when the hit feature did not change.

Evidence: `src/zoom/base.js:345-351`, `src/zoom/base.js:355`.

Suggested optimization: cache the place descriptor, rank, and sorted values per cell/data version; coalesce hit work to animation frames; update tooltip position without rebuilding its content when the feature is unchanged. Consider a spatial index over feature bounds for dense cells. Measure on the block and county levels before/after; preserve exact hit behavior and tooltip movement.

### 7. Medium, conditional: map teardown does not close registered extras

`remove(x)` calls `x.close()`, but map-level `close()` terminates only the core crew, removes the box, and loses the WebGL context. Registered extras are not closed. The hex layer’s `close()` terminates its helper worker and deletes its textures, so that cleanup is skipped when the whole map is closed. Outstanding core jobs also have no explicit cancellation/rejection path.

Evidence: `src/zoom/base.js:375`, `src/zoom/base.js:382`; `src/map/map-layers.js:38`.

Suggested fix: close every extra before losing the context and settle outstanding queue promises. Verify repeated create/close cycles do not leave workers or unresolved consumer promises.

### 8. Low, input-size dependent: hex aggregation can probe a full hash table forever

The helper grows its slot table toward twice the input count but caps the bit width at 24. Linear probing has no full-table detection. If there are more than `2^24` distinct bins, insertion can loop forever; at lower but high occupancy, probing also becomes increasingly expensive.

Evidence: `src/map/map-layers.js:21-24`.

Suggested fix: use a capacity that tracks the number of unique bins, detect a full probe cycle, and return a clear error or grow the table. Add an explicit supported input bound if larger point sets are not intended.

## Import performance and input limits

The file picker rejects files over 200 MB, but pasted text is unbounded. The declared 5-million-row check is only in the CSV path; the JSON-array path does not apply it. Reading, parsing, proposal generation, and matching are performed synchronously on the UI thread, and the parser holds the whole input plus row/column structures.

Evidence: `src/own-data/own-data-panel.js:12-20`, `src/own-data/own-data.js:5-20`.

Please apply consistent row, column, and cell-size limits to file, paste, and handoff inputs. If large local tables are a supported use case, move parsing and matching to a worker or use a chunked approach. Check cancellation responsiveness while doing so.

## Scope notes

- The live release overlay includes the versioned `own-data-2026.12.26.0130/` files. The core “Your data” path above is also present in the Gatlas source and its build patch.
- The bundled JS-modules `calm-labels` dependency is used by the Movers/change-film path. The active change-film call lays out at most 25 selected names (`testers/united-states-map/modules/shared/change-film-93f1779f.js:88-106`); this review did not establish a separate scaling defect there.
- No source fix is included in this handoff. Please reproduce and prioritize before making focused patches; keep performance claims tied to measurements.
