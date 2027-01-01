---
title: 'Installation'
permalink: /axyra/sheets/java/dev-ref/Installation
redirect_from:
  - /axyra/dev-ref/Installation
---

Axyra Sheets is not published to Maven Central. It is published as
`io.keikai:axyra-sheets` in a public Maven repository that needs no account;
declare that repository alongside the dependency. There is one artifact per
version: the same jar serves evaluation and licensed use.

# Maven

```xml
<repositories>
    <repository>
        <id>{{ site.axyra_repo_id }}</id>
        <url>{{ site.axyra_repo_url }}</url>
    </repository>
</repositories>

<dependency>
    <groupId>io.keikai</groupId>
    <artifactId>axyra-sheets</artifactId>
    <version>{{ site.axyra_version }}</version>
</dependency>
```

# Gradle

```groovy
repositories {
    mavenCentral()
    maven { url "{{ site.axyra_repo_url }}" }
}

implementation "io.keikai:axyra-sheets:{{ site.axyra_version }}"
```

The released artifacts are listed in the
[repository]({{ site.axyra_repo_url }}/io/keikai/axyra-sheets/). Each release also
has a download zip, `axyra-sheets-bin-<version>.zip`, holding the jar, the
Javadoc, the runtime dependencies, the release note, and the license texts, for
projects that do not use a Maven repository.

# Evaluation and license key

Without a license key the jar runs in Evaluation Mode: saved, rendered, and
exported output carries the evaluation marks, one process may perform at most
100 opens, saves, renders, and streaming workbook creations combined and stops
accepting them 72 hours after the first, and features that need a licensed key
(such as digital signatures) are not available. Installing a license key unlocks the same jar; nothing in the build
changes. See [Licensing and Evaluation]({{ site.axyra_devref }}/License).

Moving from an earlier `-Eval` version, or from the Enterprise Edition
repository: those versions and repositories receive no new releases. Point the
repository at `{{ site.axyra_repo_url }}` and name version
`{{ site.axyra_version }}` (or later), without a suffix.

# The native library

The engine is a native library. The Java library locates it on the **classpath**, at
`/native/<os>-<arch>/`, and extracts it on first use:

| Classpath path | Platform |
|---|---|
| `/native/osx-aarch64/libaxyra_jni.dylib` | macOS on Apple Silicon |
| `/native/osx-x86_64/libaxyra_jni.dylib` | macOS on Intel |
| `/native/linux-x86_64/libaxyra_jni.so` | Linux, glibc, x86-64 |
| `/native/linux-aarch64/libaxyra_jni.so` | Linux, glibc, aarch64 |
| `/native/windows-x86_64/axyra_jni.dll` | Windows, x86-64 |

The published JAR bundles these libraries, so the Maven or Gradle dependency
above is sufficient. If you repackage the jar, keep these resources at the same
classpath paths.

**Verify every platform you run on.** Developers on Apple Silicon with CI on
Linux x86-64 is the common pair, and a missing platform fails only at runtime,
not at build time.

To load the library from a fixed path instead, for example a pre-extracted copy
in a read-only container, set `-Daxyra.native.path=/path/to/libaxyra_jni.so`.
See [Native Library Loading]({{ site.axyra_devref }}/Native_Loader) for the
resolution order and the failure modes.

# Dependencies

The Java library pulls in `jackson-databind` — the Java and native sides exchange
structured values (styles, charts, pivot definitions, filters) as JSON across the
JNI boundary. If your application pins a different Jackson version, the library works
with any 2.x that is API-compatible.

# Java version

Java 17 or later. The API uses sealed interfaces (`CellValue`) and records
(`ImportOptions`), so earlier versions will not compile against it.

# Verifying the install

```java
import io.keikai.axyra.sheets.Workbook;
import io.keikai.axyra.sheets.formula.Functions;

public class Verify {
    public static void main(String[] args) {
        try (Workbook wb = Workbook.create()) {
            System.out.println("engine up, " + Functions.count() + " formula functions");
            System.out.println("license: " + Workbook.licenseStatus());
        }
    }
}
```

If this prints a function count, the native library loaded correctly.
