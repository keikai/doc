---
title: Modules
---

Keikai are separated into several modules, and each modules is packaged into one jar.

# keikai-ex.jar (required)
If you use Maven, adding this dependency will automatically includes the following Keikai dependencies:

* keikai.jar
* keikai-model.jar
* keikai-native.jar (the native spreadsheet engine, since 7.0)

Keikai 6.x also pulled in `keikai-poiex.jar` and `keikai-poi.jar` (a fork of Apache POI). Since 7.0 they are no longer included. See [From 6 to 7](/dev-ref/From6to7#poi-is-no-longer-on-the-classpath).

You can check a project's dependencies by the goal: `dependency:tree`

# keikai-pdf.jar (optional)
If you need to export sheets into a PDF file, you need to include this dependency.

# keikai-jsp.jar (optional)
If you need to use Keikai in a JSP, you need to include this dependency.


# keikai-jsf.jar (optional)
If you need to use Keikai in a JSF page, you need to include this dependency.
