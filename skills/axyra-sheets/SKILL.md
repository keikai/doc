---
name: axyra-sheets
description: Build Java spreadsheet workflows with Axyra Sheets or migrate POI/Aspose code. Use for Excel data, formulas, templates, charts and PDF; not Axyra Docs or the Keikai browser UI.
---

# Axyra Sheets facts

Version: `io.keikai:axyra-sheets:1.0.0`. Package:
`io.keikai.axyra.sheets`, separate from Keikai UI's `io.keikai.api`.
The common signatures and imports below are exact for this version; use them
directly without re-checking. For any other member, grep the
[API index](references/api-index.md) (one public type or member per line); never
read it whole or page through it with `sed -n`/`head`:
`grep -E '^Sheet\.(set|cell)|^PdfOptions\.Builder\.' .skill/axyra-sheets/references/api-index.md`.
Batch several types in one grep. When execution is allowed, the bounded helper
works too: `python3 .skill/axyra-sheets/scripts/api_lookup.py --version 1.0.0 --type Sheet --member setColumnWidth`.
The index lists signatures, not behavior.

```
Workbook.create()/open(Path) → Workbook (AutoCloseable) · createSheet(String) · sheet(String|int)
  · sheets() · findName(String) → NamedRange · save(Path[, SaveOptions]) · recalculate()
  · renderPdf(Path[, PdfOptions]) · static setLicense(byte[], LicenseMode) · static licenseStatus()
Sheet.cell(int r, int c) · range(String a1) · range(r1, c1, r2, c2) · usedRange()
  · importData(int r, int c, List<T>[, ImportOptions]) · freezePanes(int rows, int cols)
  · setColumnWidth(int col, double chars) · addChart(Chart) · addPivotTable(name, location, sourceRef)
  · pivotTable(int|String) → PivotTableView.refresh() · setPaperSize(int; 9=A4)
  · setLandscape(boolean) · setPrintArea(String) · fitToPage(int w, int h)
Cell.value() → CellValue · setValue(CellValue) · setFormula(String) · formula() → String|null
  · setDate(LocalDate) · style() · setStyle(CellStyle)
Range.values() → CellValue[][] · setValues(CellValue[][]) · setNumbers(double[])
  · setFormula(String) · setFormulas(String[][]) · formulas() · autoFill(Range)
  · copyTo(Sheet, int r, int c) · setStyle(CellStyle) · addValidation(Validation)
  · addConditionalFormat(ConditionalFormat)
CellValue.number(double) · text(String) · bool(boolean) · blank()
  read: if (v instanceof CellValue.Number n) n.value()
CellStyle.builder().bold().fill(Color.rgb(r, g, b)).numberFormat("#,##0.00").build() · style.toBuilder()
PdfOptions.builder().sheetNames("Report").build()
Chart.column()/bar()/line() → Chart.Builder .title(String) .series(name, valuesRef[, categoriesRef])
  .anchor(int, int, int, int) .build()
Validation.list(String...) · Validation.builder() · ConditionalFormat.builder()
  · DataLabels.value() · ImportOptions.builder()
StreamWorkbook.create(Path) · addStyle(StreamStyle) → int · startSheet(String) · row(int) → StreamRow
  · finish() · close();  StreamStyle.defaults().withNumberFormat(String).withBold()
StreamRow.addNumber(double[, int style]) · addText(String[, int style]) · addDate(LocalDate, int style) · commit()
TemplateMarkers.process(Sheet, Map<String,Object>)
```

Imports:

```
io.keikai.axyra.sheets           Workbook Sheet Cell Range CellValue CellRef NamedRange ChartView
                                 PivotTableView AggregateFunction SubtotalFunction ImportOptions
                                 AxyraException License LicenseInfo LicenseStatus LicenseMode
io.keikai.axyra.sheets.calc      CalcMode
io.keikai.axyra.sheets.style     CellStyle Color BorderStyle
io.keikai.axyra.sheets.content   Chart DataLabels Validation ConditionalFormat Table FormControl
io.keikai.axyra.sheets.io        PdfOptions ImageOptions Renderer SaveOptions FormulaPolicy
                                 StreamWorkbook StreamRow StreamStyle CsvOptions
io.keikai.axyra.sheets.template  TemplateMarkers
```

## Workbook and addressing

- `Workbook.create()` starts with no sheets. `usedRange()` is null on an empty sheet.
- `Sheet`, `Range` and `Cell` are workbook-owned views. Reads/writes after the
  owner closes throw; extracted `CellValue` records or serialized bytes are detached.
- Workbook/sheet/row/column numeric indices (including `formulaToR1C1` /
  `formulaToA1` anchors) are zero-based. A1 text is one-based. Formula
  expressions omit the leading `=`.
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

- Version 1.0.0 translates supported formulas into native ODS OpenFormula.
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
  page-header notices and PDF/image banners. Opens, saves, renders and stream creations share
  a counter of 100 per process, valid for 72 hours after the first; beyond either
  limit they throw `AxyraException`.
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
