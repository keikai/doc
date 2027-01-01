# Created-workbook defaults when migrating POI output

Applies to Axyra Sheets 1.0.0, with a Calibri 11 reference; recheck against the resolved version.
These are serialization facts, not a complete report implementation.

```java
import io.keikai.axyra.sheets.style.Color;

// Only for a newly created workbook whose reference actually uses these defaults.
book.setDefaultFont(book.defaultStyle().toBuilder()
    .fontName("Calibri").fontSize(11).fontFamily(2)
    .fontColor(Color.indexed(8)).build());
sheet.setDefaultRowHeight(15);
sheet.setDefaultColumnWidth(0);
```

- `setDefaultColumnWidth(0)` omits OOXML `defaultColWidth` in version 1.0.0. This
  matches a reference that leaves its default width implicit. It does not assign
  zero width to each column. Explicit column widths remain separate.
- `setDefaultColumnWidth(8.43)` serializes approximately 9.144285714285713,
  rather than 8.43. For this font and version, `8.43 - 5.0/7.0` serializes 8.43.
  The subtraction is font-dependent; omission is appropriate only when the
  reference also leaves the default implicit. These are not universal width units.
- Explicit POI column width `15 * 256` corresponds to Axyra
  `sheet.setColumnWidth(columnIndex, 15)`.
- `setDefaultFont` does not change row height. An opened workbook keeps its
  own stored defaults; the example is not a reason to overwrite a template's style.
- Setting a default style's `fontScheme("minor")` does not preserve that scheme
  in the saved default font on this path. Concrete font properties can match while
  future theme changes differ. Style IDs, unused records and ZIP bytes are not
  equivalence criteria.
