---
title: 'Installation (.NET)'
permalink: /axyra/sheets/dotnet/dev-ref/Installation
redirect_from:
  - /axyra/dotnet/dev-ref/Installation
---

Axyra Sheets for .NET is the NuGet package **`Axyra.Sheets`**. It is not published
to nuget.org; it is on the public Axyra NuGet feed, which needs no account. There
is one package per version: the same package serves evaluation and licensed use.

# Register the feed

Add a `nuget.config` file beside your solution (or project) file:

```xml
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <add key="axyra" value="{{ site.axyra_dotnet_feed_url }}" />
  </packageSources>
</configuration>
```

The feed is added to your other package sources; nuget.org stays available.

# Add the package

```shell
dotnet add package Axyra.Sheets
```

The command picks the newest stable version and writes the usual
`PackageReference` into the project file, which you can also add by hand:

```xml
<ItemGroup>
  <PackageReference Include="Axyra.Sheets" Version="{{ site.axyra_dotnet_version }}" />
</ItemGroup>
```

To list the versions the feed carries:

```shell
dotnet package search Axyra.Sheets --source {{ site.axyra_dotnet_feed_url }}
```

If an existing `nuget.config` lists
`https://mavensync.zkoss.org/eval/nuget/index.json`, replace that entry with the
feed above and reference version `{{ site.axyra_dotnet_version }}` or later.

# Evaluation and license key

Without a license key the package runs in Evaluation Mode: saved, rendered, and
exported output carries the evaluation marks, one process may perform at most 100
opens, saves, renders, and streaming workbook creations combined and stops
accepting them 72 hours after the first, and features that need a licensed key
(such as digital signatures) are not available.
Installing a license key unlocks the same package; nothing in the build changes.
See [Licensing and Evaluation]({{ site.axyra_dotnet_devref }}/License). Without a
license the package is used under the Axyra Sheets Trial License Agreement, which
it carries as `TRIAL_LICENSE.txt`.

# Offline install from a folder

On a machine that cannot reach the feed, install the package file
(`Axyra.Sheets.<version>.nupkg`) from a folder:

1. Download `Axyra.Sheets.<version>.nupkg` once and put it in a folder next to
   your solution, for example `./packages`.
2. Register the folder as a package source in `nuget.config`. A relative `value`
   is resolved against the `nuget.config` file's own directory:

   ```xml
   <?xml version="1.0" encoding="utf-8"?>
   <configuration>
     <packageSources>
       <add key="axyra-local" value="./packages" />
     </packageSources>
   </configuration>
   ```

3. Add the package, naming its version:

   ```shell
   dotnet add package Axyra.Sheets --version {{ site.axyra_dotnet_version }}
   ```

In CI, commit `nuget.config`, and either commit the `packages` folder or restore
the `.nupkg` into it from your artifact store before `dotnet restore`.

# The native library

The engine is a native library — `libaxyra.dylib` on macOS, `libaxyra.so` on
Linux, `axyra.dll` on Windows. The package carries one build per platform under
the standard NuGet layout `runtimes/<rid>/native/`:

| Runtime identifier | Platform |
|---|---|
| `osx-arm64` | macOS on Apple silicon |
| `osx-x64` | macOS on Intel |
| `linux-x64` | Linux, glibc 2.28 or newer, x64 |
| `linux-arm64` | Linux, glibc 2.28 or newer, arm64 |
| `win-x64` | Windows, x64 |

Nothing needs configuring: .NET's own native-asset handling copies the libraries
into the build output and loads the one for the running platform. A
platform-specific publish (`dotnet publish -r linux-x64`) copies only that
platform's library.

**Verify every platform you run on.** Developers on Apple silicon with CI on
Linux x64 is the common pair, and a missing platform fails only at runtime, not
at build time.

See [Native Library Loading]({{ site.axyra_dotnet_devref }}/Native_Loader) for the
resolution order, publishing options, and the failure modes.

# Dependencies

None. The package has no NuGet dependencies of its own: the managed assembly and
the native engine for every supported platform travel in the one package.

# .NET version

.NET 8 or later. The package targets `net8.0` and `net10.0`; a project on a later
.NET picks the nearest. The API uses records, `init` properties, `DateOnly`, and
`ReadOnlySpan<T>`, and is annotated for nullable reference types.

# Verifying the install

```csharp
using Axyra.Sheets;
using Axyra.Sheets.Formula;

using (Workbook wb = new Workbook())
{
    Console.WriteLine($"engine up, {BuiltInFunctions.Count} formula functions");
    Console.WriteLine($"license: {License.Status.State}");
}
```

If this prints a function count, the native library loaded correctly. Without a
license key the second line reads `license: Unlicensed`.
