---
title: 'Security & Support Policy'
---

Each major Keikai version has a standard five-year support lifecycle starting on the date of its initial .0 release. This period includes both Active Maintenance and Legacy Support. Potix may extend support at its discretion to align with the End-of-Support (EOS) date of the ZK version that Keikai requires.

See the [Product Release Matrix](#4-product-release-matrix-table) for each version’s requirements, support status, and EOS date.

# 1. Release Version Classifications

- **Active Maintenance** applies to the latest major Keikai release. It receives new features, bug fixes, and security updates through the regular release cycle.
- **Legacy Support** applies to earlier major versions within their standard five-year lifecycle. Maintenance is limited to applicable security fixes and critical bug fixes.
- **Extended Support** applies to versions for which Potix has extended support beyond five years. The same maintenance scope and compatibility requirements apply as under Legacy Support.

# 2. Vulnerability Remediation & Patching

For versions under Legacy Support or Extended Support, we prioritize backward compatibility and deployment stability. We generally release applicable security fixes and third-party dependency updates once a year. We will not backport fixes or updates that introduce breaking changes or are incompatible with the version’s supported environment, including its minimum Java version and required ZK version.

For vulnerabilities rated High or Critical, Potix may issue additional security updates outside the regular release schedule, depending on the impact and technical feasibility. The same compatibility requirements apply to Legacy Support and Extended Support releases regardless of severity.

Customers may need to upgrade to a newer major version to obtain security fixes that cannot be backported. For the most complete security coverage, we recommend using the latest major Keikai release. See the [ZK Security & Support Policy](https://docs.zkoss.org/zk_dev_ref/security_tips/security_and_support_policy) for more details.

# 3. After End-of-Support

Public maintenance releases for a major version end on its published EOS date.

Customers who continue to use that version may contact us to discuss support options. Depending on the issue and technical feasibility, Potix may provide a workaround or a customer-specific patch. Customers with an active M&S subscription may be able to use their support hours for this assistance. Additional fees may apply.

We deliver customer-specific patches directly to the customer and do not publish them as official updates.

# 4. Product Release Matrix Table

| Software Line | Requires | Lifecycle Classification | Support Period | End-of-Support Date |
|---|---|---|---|---|
| Keikai 7.x (First released in Oct. 2026) | ZK 10.x, Java 17+ | Active Maintenance | 5 years or longer | TBD |
| Keikai 6.x (First released in Apr. 2024) | ZK 10.x, Java 11+ | Legacy Support | 5 years or longer | TBD (aligned with ZK 10.x; no earlier than April 2029) |
| Keikai 5.x (First released in Mar. 2020) | ZK 9.x, Java 8+ | Extended Support (aligned with ZK 9.x) | Extended | December 9, 2027 |

For the End-of-Support dates of the ZK versions listed above, see the [ZK Product Release Matrix Table](https://docs.zkoss.org/zk_dev_ref/security_tips/security_and_support_policy#4-product-release-matrix-table).

*Last updated December 2026*
