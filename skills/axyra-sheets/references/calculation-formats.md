# Calculation, fill and output — 1.0.0-Beta-Eval

Use for formula fills, calculation mode or ODS/PDF conversion. The calc and io
types require these imports; a root-package wildcard does not import subpackages.

```java
import io.keikai.axyra.sheets.Sheet;
import io.keikai.axyra.sheets.Workbook;
import io.keikai.axyra.sheets.calc.CalcMode;
import io.keikai.axyra.sheets.io.FormulaPolicy;
import io.keikai.axyra.sheets.io.SaveOptions;
import io.keikai.axyra.sheets.io.PdfOptions;
import java.nio.file.Path;

final class CalculationPattern {
    static void fill(Sheet sheet, String source, String destination) {
        sheet.range(source).autoFill(sheet.range(destination));
    }
    static void recalculateBatch(Workbook book, Runnable edits) {
        CalcMode previous = book.calcMode();
        try { book.setCalcMode(CalcMode.MANUAL); edits.run(); book.recalculate(); }
        finally { book.setCalcMode(previous); }
    }
    static void saveKeepingFormulas(Workbook book, Path output) {
        book.save(output, SaveOptions.create().formulaPolicy(FormulaPolicy.KEEP));
    }
    static void pdf(Workbook book, String sheet, Path output) {
        book.renderPdf(output, PdfOptions.builder().sheetNames(sheet).build());
    }
}
```

Fill starts on the source Range; destination includes the complete intended
extent. A1 coordinates are one-based. KEEP rejects formula loss in this build;
supported ODS formulas become OpenFormula. Save alone is not recalculation.
Code patterns compile but do not establish a task's saved-file fidelity or GUI
behavior. In noexec mode describe those checks without running them.
