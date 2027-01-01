---
title: 'Axyra Sheets for .NET Quick Start'
permalink: /axyra/sheets/dotnet/quick-start/
redirect_from:
  - /axyra/dotnet/quick-start/
---
Axyra Sheets for .NET is a C# API for server-side spreadsheet processing, including reading, writing, calculating, and rendering Excel files. It supports modern formulas, charts, pivot tables, PDF/image output, and other advanced spreadsheet workflows without requiring Microsoft Office.

# Choose how you want to start

Axyra Sheets supports two equally valid development paths. Both produce the same
.NET project and use the same public API; the difference is whether you write the
first implementation yourself or collaborate with an AI coding assistant.

<div class="axyra-install-options">
  <section class="axyra-install-option">
    <h2 id="ai-assisted-development">AI-assisted development</h2>
    <p>Install the skill, describe your spreadsheet task or migration, and verify the generated application.</p>
    <a class="btn btn--success"
       href="{{ site.axyra_dotnet_devref }}/AI_Assisted_Development">Build with the Axyra Sheets skill</a>
    <span class="axyra-badge">Recommended if you are unsure</span>
  </section>
  <section class="axyra-install-option">
    <h2 id="manual-development">Manual development</h2>
    <p>Add the NuGet package, create cells and formulas, and save an XLSX file.</p>
    <a class="btn btn--success"
       href="{{ site.axyra_dotnet_tutorial }}/quick_start">Build your first workbook by hand</a>
  </section>
</div>

If you are unsure, start with the AI-assisted path. It still shows the generated
code and the commands used to build it, so you remain in control of the result.

# Continue learning

After creating your first workbook, continue with these short exercises:

1. **[Read and Write Files]({{ site.axyra_dotnet_tutorial }}/read_write)** — open an
   existing XLSX, edit it, and save it back.
2. **[Render to PDF and Images]({{ site.axyra_dotnet_tutorial }}/render)** — turn a
   workbook into a paginated PDF or a PNG.

# Requirements

- **.NET 8** or later. The package targets `net8.0` and `net10.0`.
- One of the supported platforms: macOS (x64, arm64), Linux (x64, arm64, glibc
  2.28 or newer), Windows (x64). The NuGet package carries the native engine for
  each supported platform.
- No license key is required to start. Without one, Axyra Sheets runs in
  Evaluation Mode: saved workbooks and rendered pages carry evaluation notices,
  and a process can perform at most 100 opens, saves, renders, and streaming
  workbook creations combined, within 72 hours of the first. See
  [Licensing and Evaluation]({{ site.axyra_dotnet_devref }}/License).

# Where to go next

Once the tutorial makes sense, continue with the
[Developer Reference]({{ site.axyra_dotnet_devref }}) for detailed coverage of each
area.

For the full API surface, the package ships XML documentation for every public
type, which your IDE shows as IntelliSense tooltips and in its object browser.
