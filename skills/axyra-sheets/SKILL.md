---
name: axyra-sheets
description: Build Java spreadsheet workflows with Axyra Sheets or migrate POI/Aspose code. Use for Excel data, formulas, templates, charts and PDF; not Axyra Docs or the Keikai browser UI.
---

# Axyra Sheets facts

Version: `io.keikai:axyra-sheets:1.0.0-Beta-Eval`. Package:
`io.keikai.axyra.sheets`, separate from Keikai UI's `io.keikai.api`.
The [API index](references/api-index.md) lists matching-version imports and
signatures. It is not a behavioral specification. The optional bounded lookup
script is `scripts/api_lookup.py`; its arguments include `--version`, repeated
`--type`, repeated `--member`, `--limit`, and `--offset`.

## Workbook and addressing

- `Workbook.create()` starts with no sheets. `usedRange()` is null on an empty sheet.
- `Sheet`, `Range` and `Cell` are workbook-owned views. Reads/writes after the
  owner closes throw; extracted `CellValue` records or serialized bytes are detached.
- Workbook/sheet/row/column numeric indices are zero-based. A1 text is one-based;
  formula-conversion anchors are one-based. Formula expressions omit the leading `=`.
- A sheet's `index()` reflects its current position. Repeated sheet lookups return
  different view objects; Java object identity does not identify a sheet.
- A defined name is represented by `NamedRange`: `Workbook.findName(name)` returns
  the name or null; `NamedRange.asRange()` returns its workbook-owned range.
  `Workbook.range("LineItems")` is not a defined-name resolver and throws
  `reference names no sheet`. Workbook range references identify a sheet.
- A workbook's theme may be null; `setTheme(null)` throws.

## Values, styles and calculation

- `CellValue` variants include Number, Text, Bool, Error, Blank and Array. Explicit
  text values preserve leading zeros and strings that look like formulas.
- Value writes preserve existing styles, comments and hyperlinks. `setDate` also
  adds a date format. `setStyle` replaces the whole style. Styles are immutable;
  `cell.style().toBuilder()` copies the current style before an attribute change.
- Normal writes update dependent formulas. `save` does not recalculate. Manual
  mode suspends updates until `recalculate()`. Opened files can retain trusted stale
  formula caches until dependencies change. Repeated whole-workbook recalculation
  inside a row loop repeats work; multiple phases can be needed when later writes
  consume earlier formula results.
- Bulk reads/writes reduce native-call counts. `createColumnar()` still retains
  a workbook model. Native memory is outside the Java heap.
- `StreamWorkbook` creates new, sequential XLSX output. It cannot open/edit an
  existing workbook, calculate, render, or add charts/pivots. Rows are zero-based
  and strictly increasing; every row is committed, then the writer is finished.
  Styles are registered before use; `addStyle` returns the style index.

## Formats and migration

- This Beta build translates supported formulas into native ODS OpenFormula.
  `FormulaPolicy.KEEP` rejects formula loss; ODS is not universally values-only.
- POI rows/cells have no corresponding row-allocation requirement in Axyra.
  Axyra cells are addressed directly. Column widths use characters, whereas POI
  uses 1/256-character units. `getCreationHelper` and POI `XSSF*` are not Axyra APIs.
- Created workbooks default to Calibri 11 with automatic color. Opened workbooks
  keep their stored defaults. Default row height is 15 pt; `setDefaultFont` does
  not change it. Serialized default font/theme bindings and unused style records
  can differ across libraries even when concrete font properties match.
- VBA in XLSM is preserved but never executed.

## License and runtime

- License state is process-wide. `Workbook.setLicense(token, LicenseMode.REQUIRED)`
  throws when the token is not in force. The returned `LicenseInfo` exposes
  `state()`, `reason()`, `isLicensed()`; `Workbook.licenseStatus()` reads global state.
- The one-argument license overload can reject a token without throwing and fall
  back to evaluation mode. Evaluation adds a first "Axyra Evaluation Copy" sheet,
  notice rows and page banners. Opens, saves, renders and stream creations share
  a counter of 100 per process; the 101st throws `evaluation limit reached`.
- One workbook can be used by one thread at a time. Concurrent use of the same
  workbook throws `workbook is already in use`. Separate workbooks run in parallel.
  Read-only serialized template bytes can be shared; each worker/task can open
  an independent workbook from them, including the original layout and drawings.
- Native libraries unpack under writable `java.io.tmpdir`. Heap limits do not
  bound native allocations.

## Execution mode

When the task prohibits compilation, application execution or runtime checks,
read [No-execution workflow](references/noexec-workflow.md) before implementing.
Use the task's permitted inspection commands literally. When execution is allowed,
this no-execution reference is unnecessary.

## Migration defaults

For POI/Aspose migration, consult the [created-workbook defaults recipe](references/migration-recipe.md) when matching default fonts or column/row dimensions.

## Task patterns

Read the relevant short pattern for imports and common calls:
- Cell writes/styles/validation or migration: [Writing](references/writing.md).
- Formula fills, calc mode, ODS or PDF: [Calculation/formats](references/calculation-formats.md).
- Template markers/grouping: [Templates](references/templates.md).
- Existing-workbook template copies, defined names or worker-owned workbooks: [Template copies](references/template-copies.md). Read this card for copies; the marker card is for marker expansion.
These are adaptable patterns, not task-specific expected outputs. Other API
details remain in the optional index. No helper is mandatory.
