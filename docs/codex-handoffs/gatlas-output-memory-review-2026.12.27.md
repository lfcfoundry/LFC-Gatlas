# Claude handoff: reduce Gatlas map-output memory amplification

**Requested by the owner.** Please reproduce this data-display performance risk, prepare a focused fix on a Claude branch, and add regression coverage. This handoff contains no product-code changes.

## Review basis

- Repository: `lfcfoundry/LFC-Gatlas`.
- Source baseline: `origin/main` at `02b4f6fbf0e01fc9e752fc455c86e36f711b03b0` (fetched 2026-12-27).
- Static review only. No runtime reproduction or performance measurements were run.

## P2 — “Show on the map” copies all yearly values before category rejection

The map action materializes `v.outs.flat().filter(x => x !== null)` and then, for category data, builds a complete `Set` before rejecting more than eight labels (`src/own-data/own-data-panel.js:36-42`). The flatten creates an array spanning all output years, the filter creates another array, and the set may retain every distinct category value even though the UI rejects the result once it exceeds eight. Large maps with several years or high-cardinality input can cause avoidable allocation and UI delay.

## Reproduction and fix direction

Use generated `OwnData.series` results with many places/years and categorical values that exceed eight labels. Measure the action's peak memory and responsiveness; verify the output remains identical for supported one-to-eight-category inputs.

For categories, collect labels while scanning output values and stop once the ninth distinct label is found. For numeric data, compute the required finite-value statistics without building redundant flattened/filter arrays; retain a copy only if `OwnData.breaks` demonstrably needs sortable values. Keep year-wide color breaks and null handling unchanged.

## Existing overlapping handoff

The separate input-size/paste-size concern is already documented in the December 26 source-review handoff on branch `codex/gatlas-source-review-handoff-2026-12-26`. Do not duplicate that work; this document adds only the output-flattening finding. Validate its status before implementation in case Claude has already addressed it.

## Validation expectations

- Add focused tests for null values, one through eight categories, nine categories, multiple years, and numeric outputs.
- Compare resulting labels, breaks, ramp, and painted values before/after on representative fixtures.
- Record before/after peak memory and latency for a large generated case; report browser/version and fixture dimensions. No speed claim without those measurements.
