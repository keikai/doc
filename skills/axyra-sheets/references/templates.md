# Template expansion — 1.0.0-Beta-Eval

`TemplateMarkers.process(Sheet, Map<String,Object>)` uses the names in the actual
template. A marker-only cell retains numeric/date types; mixed text is text.
`${list.field:group}` groups records; the next subtotal row uses groupname and
subtotal aggregates. Grouping preserves first appearance, not alphabetical order.

```java
import io.keikai.axyra.sheets.Sheet;
import io.keikai.axyra.sheets.style.CellStyle;
import io.keikai.axyra.sheets.template.TemplateMarkers;
import java.util.Map;

final class TemplatePattern {
    static void expand(Sheet sheet, Map<String,Object> data, int prototypeRow,
                       int firstColumn, int lastColumn, int[] detailRows) {
        CellStyle[] styles = new CellStyle[lastColumn-firstColumn+1];
        for (int c=firstColumn;c<=lastColumn;c++)
            styles[c-firstColumn]=sheet.cell(prototypeRow,c).style();
        TemplateMarkers.process(sheet,data);
        for (int row:detailRows)
            for (int c=firstColumn;c<=lastColumn;c++)
                sheet.cell(row,c).setStyle(styles[c-firstColumn]);
    }
}
```

Grouped expansion in this build can give detail cells subtotal styles. Preserve
the prototype before expansion and restore styles only on actual detail rows,
including the date/amount format; do not overwrite subtotal styles. The caller
derives detailRows from its own grouping/data contract. Formulas below expanded
rows do not automatically widen their original ranges; use aggregate markers or
update the intended total range. Unknown markers render blank: verify bindings.
