# Typed values, styles and validation — 1.0.0-Beta-Eval

Use this pattern when the task needs cell writes/styles or validation. Adapt the
parameters to the supplied workbook; do not replace a template's existing styles.
Imports are explicit because style/content types are not in the root package.

```java
import io.keikai.axyra.sheets.Cell;
import io.keikai.axyra.sheets.CellValue;
import io.keikai.axyra.sheets.Sheet;
import io.keikai.axyra.sheets.Workbook;
import io.keikai.axyra.sheets.style.CellStyle;
import io.keikai.axyra.sheets.style.Color;
import io.keikai.axyra.sheets.style.HAlign;
import io.keikai.axyra.sheets.content.Validation;
import io.keikai.axyra.sheets.content.ConditionalFormat;

final class WritingPattern {
    static Sheet newSheet(Workbook book, String name) {
        return book.createSheet(name);
    }
    static void write(Cell cell, double value) {
        cell.setValue(CellValue.number(value));
    }
    static void write(Cell cell, String value) {
        cell.setValue(CellValue.text(value));
    }
    static void format(Cell cell, String numberFormat) {
        CellStyle style = cell.style().toBuilder().numberFormat(numberFormat).build();
        cell.setStyle(style);
    }
    static void rules(Sheet sheet, String choicesRange, String amountRange,
                      String[] choices, double threshold) {
        sheet.range(choicesRange).setValidation(Validation.list(choices).toBuilder()
            .showDropdown(true).showErrorMessage(true).errorStyle("stop").build());
        sheet.range(amountRange).addConditionalFormat(ConditionalFormat.builder()
            .cellIs("greaterThan", Double.toString(threshold)).fillColor(Color.RED).build());
    }
}
```

`Cell.set` is not the typed-value method. Value-only writes preserve existing
styles; `Sheet.setNumber` resets style. For created workbooks, reusable styles may
be built from `book.defaultStyle().toBuilder()`; migration defaults use the
separate migration recipe. Formula text and numeric caches must still be checked.
