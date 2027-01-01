# Template expansion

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

Every output row takes the cell formats of its template row, and subtotal rows
keep the subtotal row's style. Use the helper above only when the task needs
detail rows restyled after expansion: preserve the prototype first and restore
styles only on actual detail rows, never on subtotal rows. The caller derives
detailRows from its own grouping/data contract. Formulas below expanded
rows do not automatically widen their original ranges; use aggregate markers or
update the intended total range. Unknown markers render blank: verify bindings.
