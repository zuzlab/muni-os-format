# Worked examples

These four examples use the [0.1.0 draft schema](../schema/0.1.0/companion.schema.json). Each companion includes the complete offered maturity schedule and points to the original PDF pages or index XML behind the terms it records. Optional information is included where useful for the example.

| Case | Source statement | Companion | What it demonstrates |
| --- | --- | --- | --- |
| **Grapeview School District, Washington** | [2013 GO school bonds](grapeview-2013/EA821289.pdf) | [JSON](grapeview-2013/companion.json) | Two new-money, unlimited-tax GO series fund school renovations. Series 2013A is federally tax-exempt and callable in part; taxable Series 2013B has no ordinary optional call but has a sinking fund. PDF pp. 1–2, 9–10 and 13. |
| **Fleming County, Kentucky** | [2024 school building revenue bonds](fleming-county-2024/P11757175.pdf) · [MSRB index XML](fleming-county-2024/P11722267.xml) | [JSON](fleming-county-2024/companion.json) | New-money financing for an elementary school. Ordinary optional calls, extraordinary redemption, and mandatory sinking-fund installments have different scopes. PDF pp. 5 and 9–11. |
| **Carnegie Mellon University** | [2013 university revenue bonds](carnegie-mellon-2013/EA791776.pdf) | [JSON](carnegie-mellon-2013/companion.json) | A public authority issues the bonds; CMU's loan payments provide repayment. The money finances a new research building, and two maturities are priced to the first call. Cover, inside cover, and p. 11. |
| **WVU Health System** | [2017 hospital revenue improvement bonds](wvu-health-system-2017/ES1195634.pdf) | [JSON](wvu-health-system-2017/companion.json) | Hospital conduit issue with an obligated group and a parity lien on gross receipts. Two 2047 term bonds have different coupons and sinking-fund schedules. Cover, inside cover, and pp. 13–18. |

## Source provenance

- **Grapeview, Carnegie Mellon, and WVU:** the FairMuni research repository's `data/xml_ind_issues/all_bond_data.csv` identified the corresponding MSRB EMMA filings. The companion values come from the full statements: [Grapeview](https://emma.msrb.org/EA544669-EA424289-EA821289.pdf), [Carnegie Mellon](https://emma.msrb.org/EA506912-EA394854-EA791776.pdf), and [WVU](https://emma.msrb.org/ES1014454-ES794283-ES1195634.pdf).
- **Fleming County:** the PDF and XML are unchanged copies from `src/remove_appendix/2024/01/PM.2024.01.12.Doc/` and `PM.2024.01.12.IndexData/` in that repository. The XML document entry links `P11757175` to this filing and provides a priced-maturity cross-check. [EMMA filing](https://emma.msrb.org/P11722267-P11323764-P11757175.pdf).

Page numbers are **1-based PDF positions**, including the cover. The original PDFs and XML are third-party source material. The examples use local security IDs, including where two bonds share a maturity date; the schema also supports CUSIP9.
