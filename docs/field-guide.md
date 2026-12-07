# Field guide: what a companion records, and why

This guide explains the 0.1.0 draft in municipal finance terms. Exact names and rules are in the [specification](../spec/README.md). Corrections and disagreements are welcome.

## How fields were chosen

We started from the questions a credit analyst has to answer, then checked them against published guidance and sample statements:

- MSRB, [Official Statements](https://www.msrb.org/Official-Statements): what investors should look for.
- GFOA, [Primary Market Disclosure](https://www.gfoa.org/materials/primary-market-disclosure): what issuers should include.
- National Federation of Municipal Analysts, [Best Practices in Disclosure](https://www.nfma.org/best-practices-in-disclosure): what analysts want, by sector.
- SEC [Rule 15c2-12](https://www.ecfr.gov/current/title-17/chapter-II/part-240/section-240.15c2-12): final statements and continuing disclosure.

The tables name the guidance that discusses each topic. The NFMA page lists detailed guides by sector; we have not yet matched individual fields to them. Citing these does not mean they require or endorse this format. Fields are generally optional, because offerings differ and statements don't all say the same things.

## The notice

Every companion begins with a notice that it is a summary, that it may contain errors, and that the official statement and legal documents control. The [suggested wording](for-issuers.md#the-notice) has not been reviewed by counsel.

## Who made this companion?

| Records | Why it matters |
| --- | --- |
| Preparer (an organization such as a municipal advisory firm) and its role | Tells a reader whose work they are relying on. |
| Revision number and date, and what changed | Shows whether this is the latest version and what was corrected. |
| Whether the issuer approved it | An issuer-approved companion and a third-party one deserve different weight. |

## Which filing is this?

| Records | Why it matters | Guidance |
| --- | --- | --- |
| Preliminary, final, amendment, supplement, advance refunding document or offering memorandum; statement date; related filings | Preliminary terms should never be mistaken for final ones. | GFOA |
| Whether series terms are estimated or final; closing expected or actual | A final OS can still contain estimates. | GFOA |

## Who pays?

| Records | Why it matters | Guidance |
| --- | --- | --- |
| Issuer, obligor, conduit borrower, obligated group, guarantor | The legal issuer is often not who pays. In the [Carnegie Mellon example](../examples/README.md), an authority issues and the university's loan payments repay. | GFOA, Rule 15c2-12 |
| One entry per series, with sector and purpose | One OS can cover series with different terms. | GFOA (purpose), NFMA (sector guides) |

## From what, and with what protection?

| Records | Why it matters | Guidance |
| --- | --- | --- |
| Pledge type, pledged source, lien priority, limits | A label such as "revenue bond" is not enough. Fleming County's pledge is rent under a lease the school board renews each year. | MSRB, GFOA |
| Insurance, guarantee, letter of credit, program support, with amount and expiration date | Grapeview has a state guarantee; the underlying and enhanced ratings differ (A2 and Aa1). | MSRB, GFOA |
| Ratings, with agency (from a [shared list](../codelists/rating-agencies.csv)), scope, status, underlying or enhanced | An expected insured rating and an assigned underlying rating are different facts. | GFOA |
| Material risks, summarized | Points the reader to deal-specific downside. A summary does not replace the risk section. | GFOA (for conduit, asset-backed and assessment debt) |

## When, and how much?

| Records | Why it matters | Guidance |
| --- | --- | --- |
| Each maturity: principal, coupon, price, yield, and what the yield is calculated to | A yield to call and a yield to maturity can't be compared directly. | GFOA |
| Payment dates and denominations | Needed to model cash flows. | MSRB |
| Optional, sinking-fund and extraordinary redemption, with the bonds each covers | "Noncallable" does not rule out a sinking fund. Grapeview's taxable series has no optional call but does have one. | MSRB, GFOA |

## What else affects the price?

| Records | Why it matters | Guidance |
| --- | --- | --- |
| Federal and state tax treatment, AMT, bank qualification | Determines the comparison group and likely buyers. | MSRB, GFOA |
| Sale method and deal parties | Supports like-for-like comparisons. A firm with several roles is listed once. | GFOA |
| Sources and uses | Shows what reaches the project, and what goes to costs. | GFOA |

## What can be checked later?

| Records | Why it matters | Guidance |
| --- | --- | --- |
| Continuing disclosure: whether it applies, who files, each party's deadline and reports, past compliance | Tells an analyst what to expect and from whom. | Rule 15c2-12, GFOA |
| Financial reports: whose, which period, audited or not, accounting basis, auditor and opinion | Shows how current the financial information is. | GFOA, Rule 15c2-12 |

## Evidence and missing values

Each fact cites a page or section, so a reader can check it. A companion links to the official statement on EMMA, the public record, and can also keep a copy beside it. The [examples](../examples/README.md) do both, so this repository is self-contained. A companion can also be included in the OS itself, printed at the back or embedded in the PDF as an attached file. Missing information is left out, never written as zero or "no". A companion can say why: not disclosed, not applicable, not yet available, not found, or conflicting sources.

## Not yet included

These matter to analysts. They are left out of this draft because they need agreed definitions first. Comments are especially welcome.

| Candidate | Open question |
| --- | --- |
| Covenants (rate, additional bonds, reserve), default and remedies | How much can be structured without distorting legal terms? |
| Tax base, collections, fund balance, debt burden, pensions | Which few figures, defined how, for tax-backed credits? |
| Pledged revenue, coverage, customer concentration | Coverage definitions differ between indentures. |
| Refunded bonds and escrow; underwriting spread and true interest cost | Which calculation conventions? |
| Legal authority and voter approval; litigation; planned borrowing; green or social labels; investor contact | Which are worth structuring? |
| Variable-rate and tender terms | Needs its own review. |
| Open identifiers (LEI, FIGI) | Are they used enough to help? |

## Does better disclosure lower borrowing costs?

Some research links disclosure to cost. These studies are about disclosure rules and document complexity, **not** about a data companion like this one:

- [Baber and Gore (2008)](https://doi.org/10.2308/accr.2008.83.3.565): municipal debt costs were 14–25 basis points lower in states requiring GAAP reporting than in states with no annual disclosure requirement.
- [Fairchild and Koch (1998)](https://doi.org/10.1086/NTJ41789365): unrated, competitively sold issues had net interest costs about 14 basis points lower in states with disclosure requirements.
- [Farrell and others (2023, working paper)](https://www.econstor.eu/handle/10419/279822): a one standard deviation increase in official statement complexity was associated with a 4.9 basis point higher offering yield spread. The authors found no such premium for general obligation bonds.

The effect is not guaranteed. [Yang (2022)](https://doi.org/10.1007/s10797-020-09654-x) found that bond markets had already priced in information that a New York fiscal monitoring program later summarized.
