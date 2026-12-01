---
title: 'Axyra Sheets Guides'
permalink: /axyra/sheets/java/guides/
redirect_from:
  - /axyra/guides/
toc: false
---

Task-oriented walkthroughs. Each one starts from an empty project and ends with
a complete, runnable program, and each links into the
[Developer Reference]({{ site.axyra_devref }}) for the full API rather than
restating it.

If you are new to Axyra Sheets, start with the
[Quick Start]({{ site.axyra_tutorial }}/quick_start) instead — it is shorter and
covers the object model these guides assume.

# Guides

| Guide | What it covers |
|---|---|
| [How to Create an Excel File in Java]({{ site.axyra_guides }}/create-excel-file-java) | An `.xlsx` from scratch: values, formulas, formatting, column widths |
| [How to Read an Excel File in Java]({{ site.axyra_guides }}/read-excel-file-java) | Opening a workbook, reading typed values in bulk, handling formula errors |
| [Read Excel Cell Values in Java]({{ site.axyra_guides }}/read-excel-cell-values-java) | Text, numbers, dates, blanks, errors, and formula results mapped to typed Java fields |
| [Read Large Excel Files Efficiently in Java]({{ site.axyra_guides }}/read-large-excel-files-efficiently-java) | Bulk range reads, bounded row batches, numeric fast paths, memory and concurrency limits |
| [Recalculate Excel Formulas in Java]({{ site.axyra_guides }}/evaluate-recalculate-excel-formulas-java) | Automatic and manual calculation, `recalculate()` vs `recalculateDirty()`, expression evaluation, formula errors |
| [Calculate Excel Formulas in Java: XLOOKUP, FILTER & More]({{ site.axyra_guides }}/calculate-modern-excel-formulas-java) | XLOOKUP prices, FILTER order detail, UNIQUE and SORT region lists, and automatic formula updates |
| [How to Create Charts in Excel Using Java]({{ site.axyra_guides }}/create-excel-charts-java) | Editable sales charts, series and axes, new data, and PNG/PDF output |
| [How to Export Excel Charts to PNG or PDF in Java]({{ site.axyra_guides }}/export-excel-charts-png-pdf-java) | Exporting an existing chart as PNG, a chart-only PDF, or a PDF report with its source data |
| [How to Apply Styles and Formatting in Excel Using Java]({{ site.axyra_guides }}/apply-excel-styles-formatting-java) | Reusable report styles, dates, currency, percentages, existing formatting, and conditional text formatting |
| [How to Convert Excel to PDF in Java]({{ site.axyra_guides }}/convert-excel-to-pdf-java) | Server-side PDF rendering, page setup, fonts, watermarks |
| [How to Write Data to Excel in Java]({{ site.axyra_guides }}/write-data-to-excel-java) | Populating a sheet from a `ResultSet` or JSON, including very large exports |
| [Export Database Data to Excel with Java and JDBC]({{ site.axyra_guides }}/export-database-to-excel-java) | Mapping JDBC results to typed cells and streaming large database exports |
| [Import Excel Data into a Database with Java]({{ site.axyra_guides }}/import-excel-to-database-java) | Validating uploaded rows, inserting batches, and returning an annotated error workbook |
| [Spring Boot Excel Import and Export]({{ site.axyra_guides }}/spring-boot-excel-import-export) | XLSX and PDF download endpoints, workbook uploads, and production deployment settings |
| [How to Export Excel Files in Java]({{ site.axyra_guides }}/export-excel-files-java) | XLSX, XLS, CSV, ODS, JSON, PDF, HTML, encryption, and values-only output |
| [Automate Excel Reports in Java with Templates]({{ site.axyra_guides }}/generate-excel-reports-java) | Filling a designed template with template markers, totals, PDF output, and scheduling |
| [Populate a Profit and Loss Excel Template from Java]({{ site.axyra_guides }}/populate-excel-template-database-java) | Querying database totals, filling a fixed P&L template, and verifying formulas |
| [Fill an Excel Template with Java Data Using Axyra Agent Skill]({{ site.axyra_guides }}/fill-excel-template-agent-skill-java) | Asking a coding assistant to fill an existing template, expand formatted rows, and verify the completed report |
| [Migrate Apache POI to Axyra Sheets with the Axyra Agent Skill]({{ site.axyra_guides }}/migrate-apache-poi-agent-skill-java) | Translating a POI sales report with AI assistance and comparing saved values, formulas, formatting, and totals |
| [How to Migrate Apache POI to Axyra Sheets in Java]({{ site.axyra_guides }}/migrate-apache-poi-to-axyra-java) | Manual API mapping, Java code comparisons, and preserving report values, formulas, and formatting |

# Where to go next

- [Quick Start]({{ site.axyra_tutorial }}/) — the guided path, in order
- [Developer Reference]({{ site.axyra_devref }}) — the API, by topic
- [Supported Formats]({{ site.axyra_devref }}/Supported_Formats) — what is
  modeled, what is preserved, and the known limits
