---
title: 'Supported Formula Functions'
permalink: /axyra/sheets/java/dev-ref/Supported_Formula_Functions
---

Axyra Sheets for Java `{{ site.axyra_version }}` reports these 515 built-in functions. To check another installed version, use `Functions.list()` as shown in [Formulas](/axyra/sheets/java/dev-ref/Formulas).

# Usage notes

- With one `known_x` variable, `LINEST`, `LOGEST`, `TREND` and `GROWTH` accept
  the data in rows or in columns.
- For several `known_x` variables, use `LINEST` with the data in columns: one
  column for `known_y` and one column per variable. For data laid out in rows,
  wrap both arguments in `TRANSPOSE`, for example
  `=LINEST(TRANSPOSE(B1:G1), TRANSPOSE(B2:G3))`.
- `LOGEST`, `TREND` and `GROWTH` take a single `known_x` variable; with several
  variables they return `#REF!`.

# Functions

{% include axyra_supported_functions.md %}
