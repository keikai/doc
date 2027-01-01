# Performance decisions

Use only for performance work or large data. The ratios below are one sample on
1.0.0, not guarantees; remeasure the required workload on its resolved version, not
every ordinary task. State the data shape, scales and memory/time constraints.

- Every normal write already updates its dependent formulas. Whole-workbook
  `recalculate()` inside a row loop repeats that work. Move it to the point where
  results are needed or before saving manual/stale workbooks. Multiple calculation
  phases can be necessary when later writes consume earlier formula results.
- Bulk `Range.values()` / `setValues()` reduce native calls. In a 100k-cell sample,
  bulk reads were more than 10x and bulk writes about 3x faster than per-cell calls.
  Bulk `setFormulas` was not faster than per-cell `setFormula`.
- Find the data extent once with `usedRange()` or bounded column reads instead of
  repeated cell probes. Preserve blank-row stopping rules and existing formatting.
- Prefer bounded primitive/batch buffers over collecting all intermediate records.
  `Workbook.createColumnar()` can suit numeric columns, but still retains the
  workbook in memory. It is not constant-memory streaming.
- `StreamWorkbook` bounds memory for new sequential output only. It cannot open or
  modify an existing workbook, recalculate, render, or add charts/pivots. Its strict
  row order, commit/finish and registered-style rules are in
  [enterprise.md](enterprise.md). Explain the trade-off of the chosen design.
- For comparison, use a small sample that shows the trend (for example 1k/5k rows)
  and the requested target sizes. Do not run a known slow baseline at full scale
  unless required. Separate generation, compilation, application time and RSS;
  native workbook memory is outside the Java heap.

Verify requested values, formulas and effective formats before accepting a speedup.
Do not add a benchmark suite to a task that did not ask for performance work.
