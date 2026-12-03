---
title: 'Sheet'
---

Keikai provides [`Range`](https://keikai.io/javadoc/latest/io/keikai/api/Range.html) methods to create, delete, and clone a sheet.

# Create
[`createSheet(String name)`](https://keikai.io/javadoc/latest/io/keikai/api/Range.html#createSheet%28java.lang.String%29)


# Delete
[`delete()`](https://keikai.io/javadoc/latest/io/keikai/api/Range.html#deleteSheet%28%29)

# Clone
Clone the current sheet by [`cloneSheet(String name)`](https://keikai.io/javadoc/latest/io/keikai/api/Range.html#cloneSheet%28java.lang.String%29)

Clone a sheet from another Book e.g. a Book as a template by [`cloneSheetFrom(String name, Sheet sheet)`](https://keikai.io/javadoc/latest/io/keikai/api/Range.html#cloneSheetFrom%28java.lang.String,io.keikai.api.model.Sheet%29)


# Hide/Unhide

```java
Ranges.range(srcSpreadsheet.getSelectedSheet()).setSheetVisible(Range.SheetVisible.HIDDEN);
Ranges.range(srcSpreadsheet.getSelectedSheet()).setSheetVisible(Range.SheetVisible.VISIBLE);
```