---
title: 'From 5 to 6'
redirect_from:
  - /dev-ref/Upgrade_Notes
---

This document provides information on upgrading from version 5 to version 6.

# Upgrade JAR

```xml
		<dependency>
			<groupId>io.keikai</groupId>
			<artifactId>keikai-ex</artifactId>
			<version>6.0.0</version>
		</dependency>
```

# Javadoc

[keikai.io/javadoc/latest](https://keikai.io/javadoc/latest/) documents
the latest Keikai release (7.x), which no longer includes the POI
classes. Use the Javadoc for your version instead:

| Version | Javadoc | POI package |
| --- | --- | --- |
| 6.3.0 | [keikai.io/javadoc/spreadsheet/6.3.0](https://keikai.io/javadoc/spreadsheet/6.3.0/) | `org.apache.poi` |
| 6.2.0 | [keikai.io/javadoc/spreadsheet/6.2.0](https://keikai.io/javadoc/spreadsheet/6.2.0/) | `org.apache.poi` |
| 6.1.0 | [keikai.io/javadoc/spreadsheet/6.1.0](https://keikai.io/javadoc/spreadsheet/6.1.0/) | `org.apache.poi` |
| 6.0.0 | [keikai.io/javadoc/spreadsheet/6.0.0](https://keikai.io/javadoc/spreadsheet/6.0.0/) | `org.apache.poi` |
| 5.12.2 | [keikai.io/javadoc/spreadsheet/5.12.2](https://keikai.io/javadoc/spreadsheet/5.12.2/) | `org.zkoss.poi` |

# Incompatible Changes
## Based on ZK 10
When including Keikai 6.0.0, you need to use ZK 10.0.0 or later. To upgrade to ZK 10, please see ["Important Upgrade Note"](https://www.zkoss.org/wiki/Small_Talks/2024/February/New_Features_of_ZK_10.0.0#Important_Upgrade_Notes).

## Adopt Apache POI
From 6.0.0, Keikai POI now bases on [Apache POI 5](https://poi.apache.org/).

### Change package from `org.zkoss.poi` to `org.apache.poi`
The previous `zpoi` was our custom ZK POI based on Apache POI. The API is the same; the main difference is the **package name**. If your code references classes from `zpoi`, replace the package `org.zkoss.poi.*` with `org.apache.poi.*` (see [KEIKAI-684](https://tracker.zkoss.org/browse/KEIKAI-684) and [KEIKAI-670](https://tracker.zkoss.org/browse/KEIKAI-670)).

For most methods, updating the import statements is enough. The methods below need changes to their usage.

### org.apache.poi.ss.formula.SheetRangeEvaluator
See [`SheetRangeEvaluator`](https://keikai.io/javadoc/spreadsheet/6.0.0/org/apache/poi/ss/formula/SheetRangeEvaluator.html) (6.0.0).

Before:
`SheetRangeEvaluator.getEvalForCell(int rowIndex, int columnIndex)`

After:
`SheetRangeEvaluator.getEvalForCell(int sheetIndex, int rowIndex, int columnIndex)`

**Example Usage**

Before:
```java
public class MyCell implements FreeRefFunction {
    @Override
    public ValueEval evaluate(ValueEval[] valueEvals, OperationEvaluationContext context) {
        ValueEval evalCell = context.getRefEvaluatorForCurrentSheet()
                .getEvalForCell(context.getRowIndex(), context.getColumnIndex());
```

After:
```java
public class MyCell implements FreeRefFunction {
    @Override
    public ValueEval evaluate(ValueEval[] valueEvals, OperationEvaluationContext context) {
        ValueEval evalCell = context.getRefEvaluatorForCurrentSheet()
                .getEvalForCell(context.getSheetIndex(), context.getRowIndex(), context.getColumnIndex());
```

### org.apache.poi.ss.formula.eval.RefEval
See [`RefEval`](https://keikai.io/javadoc/spreadsheet/6.0.0/org/apache/poi/ss/formula/eval/RefEval.html) (6.0.0).

Before:
`RefEval.getInnerValueEval()`

After:
`RefEval.getInnerValueEval(int sheetIndex)`

## Other API Changes
* Replace `io.keikaiex.ui.dialog.Formulas.getFormulaInfos()` with `io.keikaiex.ui.dialog.Formulas.getFormulaInfosByCategory()`.

# JDK 11
The binary-compatible level is Java 11. Please make sure to use Java 11 or higher, combined with either a javax or Jakarta EE compatible environment.

For details, see [release note](https://keikai.io/releasenotes).

# Current Known Issues:
[See them in our tracker](https://tracker.zkoss.org/issues/?jql=project%20%3D%20KEIKAI%20AND%20issuetype%20%3D%20Bug%20AND%20status%20%3D%20Open%20AND%20affectedVersion%20%3D%206.0.0%20ORDER%20BY%20priority%20DESC%2C%20updated%20DESC)

You can find a workaround (if available) in the attached file of each bug page .

