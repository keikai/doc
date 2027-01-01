---
title: 'Architecture'
permalink: /axyra/sheets/java/dev-ref/Architecture
redirect_from:
  - /axyra/dev-ref/Architecture
---

Useful background when you are reasoning about performance, about what is
modelled versus preserved, or about why an API is shaped the way it is.

# Layers

```
┌─────────────────────────────────────────────────────────────┐
│  API        Java library (io.keikai.axyra.sheets)           │
├─────────────────────────────────────────────────────────────┤
│  Bridge     JNI binding to the native library               │
├─────────────────────────────────────────────────────────────┤
│  File I/O   XLSX · XLSM · XLSB · XLS · ODS · CSV · JSON     │
│  Rendering  PDF · images · SVG · HTML                       │
├─────────────────────────────────────────────────────────────┤
│  Formulas   parser, evaluator, 500+ functions               │
├─────────────────────────────────────────────────────────────┤
│  Formats    number and date format codes                    │
├─────────────────────────────────────────────────────────────┤
│  Model      workbook, sheets, cells, ranges, styles,        │
│             charts, pivot tables                            │
└─────────────────────────────────────────────────────────────┘
```

The engine is one native library that is shared by the Java and .NET SDKs. It
contains the workbook model, the formula engine, number formats, file reading
and writing, rendering, and licensing. The model holds both the row-oriented and
the columnar storage backends.

Each layer depends only on layers below it. The model does not know about file
formats, and the formula engine does not know about rendering, so file-format
handling is independent of how a formula evaluates.

The workbook is the model's hub — the object nearly everything else is reached
through, and the reason `Workbook` is the root of the Java API too.

# The JNI boundary

This is the part with practical consequences.

The Java API is a thin, typed layer. A `Workbook` holds a native handle;
`Sheet`, `Range`, and `Cell` are lightweight views that carry coordinates, not
data. Nothing is mirrored on the Java side.

That means:

- **Every call crosses the boundary.** A crossing is cheap but not free, so a
  loop over 100,000 cells makes 100,000 crossings. `Range.values()` makes one.
  This is why the bulk accessors exist and why they are usually several times
  faster — see
  [Cells and Ranges]({{ site.axyra_devref }}/Cell_and_Range).
- **Structured values cross as JSON.** Styles, charts, pivot definitions, and
  filters are serialised rather than mapped field by field, which is why the library
  depends on Jackson. It also means these objects are cheap to cache on the Java
  side and comparatively expensive to set in a tight loop.
- **Views are only valid while the workbook is open.** Closing a workbook frees
  the native model; using a derived `Sheet`, `Range`, or `Cell` afterwards throws
  `IllegalStateException`.
- **Native memory sits outside the JVM heap**, so `-Xmx` does not bound it and
  the garbage collector does not reclaim it. Closing workbooks is not optional.

# Modelled versus preserved

The engine distinguishes two kinds of content, and the distinction shows up
throughout the documentation:

**Modelled** content is parsed into the model, computed where applicable,
adjusted by structural edits, written back, and rendered. Formulas, styles,
charts, pivot tables, conditional formats, and drawings are modelled.

**Preserved** content is carried through a round trip byte-for-byte without being
interpreted. VBA projects, ActiveX controls, custom XML parts, OLE embeddings,
and unknown extension lists are preserved.

Preservation is what lets a `.xlsm` keep its macros, and what lets a workbook
using an Excel feature newer than your build survive a round trip. It is not the
same as support: a preserved part will not be recalculated, rendered, or adjusted
when you insert a row. If a feature matters to your application logic, confirm
that it is modelled.

# Correctness methodology

Behaviour is derived from measurement rather than from specification reading:
the engine's output is compared against Microsoft Excel's actual behaviour on
generated cases, and the derived rules are what the implementation targets. This
is why the documentation prefers `Functions.list()` over a printed function list.
To confirm that a workbook behaves as in Excel, test it with your own files.

# Relationship to Keikai Spreadsheet

Keikai Spreadsheet, the browser UI component, uses Axyra Sheets as its engine
since Keikai 7. Its own API (`io.keikai.api.*`) is unchanged and
remains supported. See
[Axyra Sheets vs. Keikai Spreadsheet]({{ site.axyra_devref }}/Axyra_vs_Keikai).
