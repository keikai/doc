---
title: 'Security & Support Policy'
---

Keikai runs on ZK Framework, so each Keikai generation's lifecycle is tied to the ZK version it requires. This page lists the lifecycle classification and End-of-Support (EOS) date for each Keikai generation. Lifecycle tiers, patching cadence, and post-lifecycle support follow the [ZK Security & Support Policy](https://docs.zkoss.org/zk_dev_ref/security_tips/security_and_support_policy).

# 1. Release Version Classifications

- **Active Maintenance Generation**: The latest major Keikai version. It receives new features, fixes, and security updates through the regular release cycle.
- **Legacy Support Generation**: The major version immediately preceding the active generation. It receives security fixes and critical fixes for at least 5 years from its initial .0 release date.
- **Extended Support**: A generation past its Legacy period whose support has been extended to align with the End-of-Support date of the ZK version it runs on. It receives security fixes and critical fixes only.

# 2. Vulnerability Remediation & Patching

Security updates for Keikai are triaged and delivered according to the generation's lifecycle classification, and are always provided within the supported environment of the affected generation (including its minimum Java version and required ZK version). See the [ZK Security & Support Policy](https://docs.zkoss.org/zk_dev_ref/security_tips/security_and_support_policy) for details on release cadence, high-severity exceptions, and on-demand triage.

The final scheduled maintenance release for Keikai 5.x is planned for summer 2027. Between that release and the End-of-Support date, critical and high-severity security issues continue to be addressed through out-of-band patches or mitigation guidance.

For the most complete security coverage, we recommend running the Active Maintenance Generation. Customers with specific security requirements on earlier generations are encouraged to contact us to discuss their options.

# 3. After End-of-Support

Once a Keikai generation reaches its End-of-Support date, public maintenance releases for that generation end. Customers with an active M&S subscription may use support hours to request workarounds or customer-specific patches; these are delivered to the customer and are not released as official updates. Additional support hours can be purchased when needed. For longer-term requirements, contact us to arrange a custom extended support agreement.

# 4. Product Release Matrix Table

| Software Line | Requires | Lifecycle Classification | Minimum Guaranteed Support | Official End-of-Support Date |
|---|---|---|---|---|
| Keikai 7.x (First released in Oct. 2026) | ZK 10.x, Java 17+ | Active Maintenance | Throughout Active Lifecycle | TBD |
| Keikai 6.x (First released in Apr. 2024) | ZK 10.x, Java 11+ | Legacy Support | 5 years from 6.0 release | TBD (aligned with ZK 10.x; no earlier than April 2029) |
| Keikai 5.x (First released in Mar. 2020) | ZK 9.x, Java 8+ | Extended Support (aligned with ZK 9.x) | Extended from 5-Year Min | December 9, 2027 |

For the End-of-Support dates of the ZK versions listed above, see the [ZK Product Release Matrix Table](https://docs.zkoss.org/zk_dev_ref/security_tips/security_and_support_policy#4-product-release-matrix-table).

(last update: Dec, 2026)
