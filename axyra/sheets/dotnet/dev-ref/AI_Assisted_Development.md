---
title: 'AI-Assisted Development (.NET)'
permalink: /axyra/sheets/dotnet/dev-ref/AI_Assisted_Development
redirect_from:
  - /axyra/dotnet/dev-ref/AI_Assisted_Development
excerpt: 'Use Codex or Claude Code with the Axyra Sheets .NET skill to create, migrate, and verify C# spreadsheet workflows.'
---

# Axyra Agent Skill for .NET

Use the **axyra-sheets-dotnet** skill with Codex or Claude Code to build a C#
spreadsheet application or migrate an existing one. The skill covers workbook
editing, formulas, template reports, charts, streaming exports, and PDF rendering.

Choose the .NET skill for the `Axyra.Sheets` NuGet package. It explains C#
properties, indexers, and collections. For example, `sheet["D2"]` returns a
range, while `sheet[1, 3]` returns the individual cell at D2. For a Java project,
use the [Java skill]({{ site.axyra_devref }}/AI_Assisted_Development).

# Get the Axyra Sheets .NET skill

{% include axyra_skill_install.html skill="axyra-sheets-dotnet" label="Axyra Sheets .NET" %}

After a manual download, extract the folder so your assistant can find
`axyra-sheets-dotnet/SKILL.md`. Start a new session after installation.

| Assistant | Install the folder under | Invoke in a prompt |
| --- | --- | --- |
| OpenAI Codex | `~/.codex/skills/` or `$CODEX_HOME/skills/` | `$axyra-sheets-dotnet` |
| Claude Code | `~/.claude/skills/` or your project's `.claude/skills/` | `/axyra-sheets-dotnet` |

For other assistants, ask the agent to read the extracted
[SKILL.md](https://github.com/keikai/doc/tree/master/skills/axyra-sheets-dotnet)
before editing your project.

The skill's API index targets `Axyra.Sheets` **{{ site.axyra_dotnet_version }}**.
Follow [Installation]({{ site.axyra_dotnet_devref }}/Installation) to configure
NuGet separately. If your project uses another version, keep it and ask the
agent to check that package's XML documentation for differing APIs.

# Start with a focused prompt

Give your assistant the project file, a small input, and an expected result.
Try this in a new project with the .NET skill enabled.

```text
Create a .NET 8 console app with Axyra.Sheets {{ site.axyra_dotnet_version }}.
Use evaluation mode and keep its notices. Add a Sales sheet with the headers
Region, Q1, Q2, Total. Enter East, 120, 80 and West, 75, 50 on rows 2 and 3.
Use formulas for column D, make the header bold, and freeze the first row.
Save output/sales.xlsx. Build and run the app, then reopen the file and
verify that D2 and D3 still contain formulas and evaluate to 200 and 125.
Report the commands, output path, and any checks you could not run.
```

# Build and verify

Run `dotnet build` and `dotnet run` from the console project directory.
Reopen the saved file and look up the sheet by name. In
[Evaluation Mode]({{ site.axyra_dotnet_devref }}/License), a notice sheet
can change sheet indices. Check numeric types as well as displayed values.
If formulas have stale cached results, recalculate before saving and verify
the reopened results. If execution is unavailable, ask for a list of untested
assumptions and commands to run locally.

# More prompt examples

## Update an existing workbook

> Open orders.xlsx and update the quantity for order 0017 on the Orders sheet
> to 12. Keep the order ID as text. Save a separate copy and verify that
> the total changed, the currency format survived, and other orders are intact.

See [Read and Write Files]({{ site.axyra_dotnet_tutorial }}/read_write).

## Generate an invoice and PDF

> Use my invoice template and three sample line items. Fill the template,
> recalculate totals, and save both XLSX and PDF. Compare the invoice total
> with the sum of the inputs. Inspect the PDF for clipped columns and misplaced
> page breaks, and flag any fonts missing on the target server.

See [Template reports]({{ site.axyra_dotnet_guides }}/generate-excel-reports-csharp)
and [PDF conversion]({{ site.axyra_dotnet_guides }}/convert-excel-to-pdf-csharp).

## Stream a large export

> Export 250,000 records to a new XLSX file in input order. Use StreamWorkbook
> and reuse styles. Measure elapsed time and peak memory. Verify the row count
> and sample the first and last records in a separate read-back step.

[Streaming]({{ site.axyra_dotnet_devref }}/Streaming) is for new, sequential
exports. Use a full workbook for editing, calculation, or rendering.

## Migrate a C# report

> Replace the ClosedXML export in this project with Axyra.Sheets. Run both
> implementations on the same sample workbook. Compare sheet names, cell types,
> formulas, number formats, and frozen panes. List any differences and keep
> the original output as a baseline.

For NPOI, EPPlus, or Aspose.Cells for .NET, provide the same baseline and
the original source. Ask the assistant to preserve the report's behavior
when the APIs differ.

# Run the examples

From the [examples repository](https://github.com/keikai/axyra-sheets-examples/tree/main/dotnet),
open the `dotnet/` directory and run these commands with the .NET 8 SDK.

```shell
dotnet build Axyra.Sheets.Examples.sln
dotnet run --project src/Axyra.Sheets.Examples -- tutorial/quick-start
dotnet run --project src/Axyra.Sheets.Examples -- feature-demo/insert-chart
```

Inspect the files in `output/`. Give the assistant one example and your own
input schema, then ask it to adapt the example and repeat the checks.
For a step-by-step walkthrough, see [Manual Development]({{ site.axyra_dotnet_tutorial }}/quick_start).

{% include axyra_cta.html touchpoint="dotnet_ai_quickstart_end" ab=true %}
