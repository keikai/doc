---
title: 'Supported Formats (.NET)'
permalink: /axyra/sheets/dotnet/dev-ref/Supported_Formats
redirect_from:
  - /axyra/dotnet/dev-ref/Supported_Formats
---

This page describes Axyra Sheets for .NET **{{ site.axyra_dotnet_version }}**: the
formats it opens, saves and renders, and what each format can carry. Format-specific
limits are listed under [Known limits](#known-limits).

| Format | Open | Save | Main considerations |
|---|---|---|---|
| XLSX | Yes | Yes | Default choice for modern workbooks |
| XLSM | Yes | Yes | VBA is preserved; macros are never executed |
| XLSB | Yes | Yes | Binary workbook; threaded comments are not written (see [Known limits](#known-limits)) |
| XLS | Yes | Yes | Legacy format: 65,536 rows, 256 columns; comments are not read, validation and conditional formats are not written |
| ODS | Yes | Yes | Values and formulas only; styles and other content are lost; no encrypted output |
| CSV | Yes | Yes | One sheet; values only; no workbook styles or formulas |
| JSON | Yes | Yes | Array of row objects; first sheet on export; values only |
| PDF | No | Render | Page layout, fonts and export options determine appearance |
| PNG, SVG, JPEG, GIF, BMP, TIFF | No workbook import | Render | Sheet images; not editable spreadsheet files |
| HTML | No workbook import | Export | HTML representation of workbook content |

Use `WorkbookFormat` for byte/stream I/O and filenames with recognized extensions
for file I/O. Image bytes can also be inserted as workbook pictures; that is a
separate operation from opening an image as a workbook.

CSV defaults to the active sheet; `SaveCsv` can select a named sheet. JSON exports
the first sheet, even when another sheet is active. CSV and JSON evaluation
exports carry an extra notice row. They cannot store a whole workbook faithfully.

To confirm that a converted file keeps what your workflow needs, open the saved
output and check its cells, formulas and content. For encryption/signatures and format policies see
[Import and Export]({{ site.axyra_dotnet_devref }}/Import_and_Export).

# Known limits

- **`.xls` (BIFF8) is limited to 65,536 rows and 256 columns per sheet**; saving a
  larger workbook loses what does not fit. Cell comments are not imported from
  `.xls`; data validation and conditional formats are not written to `.xls`. Use
  `.xlsx` or `.xlsb` for full fidelity.
- **Threaded comments are not written to `.xlsb`.** Saving a workbook that has
  threaded comments as `.xlsb` throws `AxyraIoException` instead of dropping them;
  save it as `.xlsx` to keep them.
- **`.ods` carries values and formulas only.** A round trip through `.ods` loses
  styles (such as bold text and column widths), freeze panes, comments,
  hyperlinks, data validation, conditional formats, and charts. An encrypted save
  to `.ods` is refused.
- **CSV and JSON are one sheet of values.** No formulas, styles, or objects
  survive them.
