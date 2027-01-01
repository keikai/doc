---
title: 'Template Markers (.NET)'
permalink: /axyra/sheets/dotnet/dev-ref/Template_Markers
redirect_from:
  - /axyra/dotnet/dev-ref/Template_Markers
---

`TemplateMarkers.Process` fills a sheet in place from .NET objects or a dictionary.
Open a fresh template for each report. A marker-only cell keeps a numeric value;
mixed text such as `Amount: ${amount}` becomes text.

```csharp
using Axyra.Sheets;
using Axyra.Sheets.Template;

using Workbook wb = new();
Sheet sheet = wb.Sheets.Add("Report");
sheet["A1:B3"].SetValues(new object?[,]
{
    { "Region", "Amount" },
    { "${lines.region}", "${lines.amount}" },
    { "Total", "${lines.amount:sum}" },
});
var data = new Dictionary<string, object?>
{
    ["lines"] = new List<object>
    {
        new { Region = "North", Amount = 12.5 },
        new { Region = "South", Amount = 7.5 },
    },
};
TemplateMarkers.Process(sheet, data);
wb.Save("report.xlsx");
```

In automatic mode, filling a marker updates formulas that depend on its cell. If the workbook uses manual calculation, or you need to refresh cached results for untouched formulas such as `NOW()`, call `wb.Recalculate()` once after filling and before saving or exporting to PDF.

A list marker repeats its template row. Supply repeating data as a `List<T>` (or
another non-array `IList`); arrays are not expanded. Lowercase marker paths can resolve PascalCase .NET properties.

Aggregate suffixes include `sum`, `avg`, `count`, `min` and `max`. Use an aggregate
marker for totals: a formula such as `SUM(B2:B2)` below a repeated block is not
widened automatically. Formulas inside a repeated row shift relative references;
absolute references stay fixed.

Unknown markers render blank. Empty lists blank their marker cells without
inserting rows. Output rows take template-row formatting; dates need a suitable
number format in that template.

{: .notice--info}
**Tip:** Try a template with zero, one and several records before you rely on it,
then open the saved result to see the value types, expanded formulas and totals.

{: .notice--info}
**Runnable example:** [`DevRef/TemplateMarkersExample.cs`]({{ site.axyra_dotnet_examples }}/src/Axyra.Sheets.Examples/DevRef/TemplateMarkersExample.cs)
in the .NET examples project. Run it with
`dotnet run --project src/Axyra.Sheets.Examples -- dev-ref/template-markers`.
