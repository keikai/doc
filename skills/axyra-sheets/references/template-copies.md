# Workbook template copies and defined names — 1.0.0-Beta-Eval

Use for copying an existing workbook and filling named ranges, including separate
workbooks in worker tasks. This is not TemplateMarkers expansion. This card is
self-contained for ownership, copies, typed writes and names; writing.md is only
needed for additional style/validation operations.

Install the process license once before opening the source. Open the original
template once and save detached XLSX bytes. Workers share these read-only bytes,
never a Workbook, Sheet, Cell or Range. Each job opens and closes its own workbook.
Value-only writes retain existing styles. Keep the template's formats unless the
task requests changes. Names, output paths, calculations and worker count come
from the task; resolve unknown names at runtime if archive inspection is barred.

```java
import io.keikai.axyra.sheets.CellValue;
import io.keikai.axyra.sheets.NamedRange;
import io.keikai.axyra.sheets.Range;
import io.keikai.axyra.sheets.Workbook;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import java.util.function.BiConsumer;
import java.util.function.Function;

final class TemplateCopies {
    static byte[] snapshot(Path source) {
        try (Workbook template = Workbook.open(source)) {
            return template.saveBytes("xlsx");
        }
    }
    static Range named(Workbook book, String name) {
        NamedRange defined = book.findName(name);
        if (defined == null)
            throw new IllegalArgumentException("Missing name " + name
                    + "; available: " + book.names().stream().map(NamedRange::name).toList());
        Range range = defined.asRange();
        if (range == null) throw new IllegalArgumentException("Name is not a range: " + name);
        return range;
    }
    static void put(Workbook book, Range range, CellValue value) {
        book.sheet(range.sheetIndex()).cell(range.firstRow(), range.firstColumn()).setValue(value);
    }
    static <T> void render(byte[] template, List<T> jobs, int workers,
                          BiConsumer<Workbook,T> fill, Function<T,Path> output) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(workers);
        List<Future<?>> futures = new ArrayList<>();
        try {
            for (T job : jobs) futures.add(pool.submit(() -> {
                try (Workbook book = Workbook.openBytes(template, "xlsx")) {
                    fill.accept(book, job);
                    book.recalculate();
                    book.save(output.apply(job));
                }
                return null;
            }));
            pool.shutdown();
            for (Future<?> future : futures) future.get();
        } finally {
            pool.shutdownNow();
            if (!pool.awaitTermination(1, TimeUnit.MINUTES))
                throw new IllegalStateException("Workers did not terminate");
        }
    }
}
```

Use `CellValue.text` for identifiers and `CellValue.number` for numeric values.
`Range.firstRow/firstColumn/lastRow/lastColumn/rowCount/colCount/sheetIndex` provide
zero-based coordinates and inclusive bounds. `Workbook.range(name)` does not
resolve defined names. Check line capacity against totals without rebuilding the
template. Retain requested timing/reporting, arithmetic and independent fidelity
checks; this pattern does not establish saved-file preservation or visual quality.
No compilation, helper execution or timing probe is allowed in noexec mode.
