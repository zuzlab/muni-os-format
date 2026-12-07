# Muni OS Format 0.1.0 — draft specification

A companion is a JSON record of selected facts as reported in one U.S. municipal official statement. The [JSON Schema](../schema/0.1.0/companion.schema.json) defines field names, types and permitted values. The [worked examples](../examples/README.md) show how the fields apply to different offerings. Exact legal terms remain in the original filing and governing documents.

## Record structure

| Required field | Meaning |
| --- | --- |
| `schemaVersion` | `"0.1.0"` for this draft. This is the format version, not the revision of the filing. |
| `notice` | Plain-language statement of what the companion is and that the official statement controls. Required; the [suggested wording](../docs/for-issuers.md#the-notice) can be replaced on counsel's advice. |
| `document` | The primary filing: type, title, source and evidence. Record the statement date, posting date, filing IDs and known related filings separately. A preliminary statement and its final version can each have their own companion. |
| `sources` | Map of local source IDs to source files or URLs. Resolve `path` relative to the directory containing the companion. When both are supplied, `path` and `url` identify the same source. |
| `evidence` | Map of local evidence IDs to locators within sources. Each locator's `sourceId` is a key in `sources`. |
| `entities` | Parties such as the legal issuer, conduit borrower, obligated group, group agent and guarantor. A party can have more than one role. |
| `issues` | One entry per offered issue or series. Each entry identifies its issuer, instrument, and title. Attach purposes, par, payment and security terms, pledges, ratings, credit support, tax, and continuing disclosure at the applicable series level. |

An optional `schemaUrl` gives readers an absolute URL where they can find the schema for `schemaVersion`. A direct JSON URL or a repository file view (such as GitHub's `blob` page) is valid. Prefer a release tag or commit hash to a branch name, which can point to different contents over time. Publishers can link to an equivalent copy in their own repository. The link is for discovery; conformance is still checked against the Muni OS Format schema for the declared `schemaVersion`.

Use `issuerRef`, `obligorRefs`, `entityRef`, `providerRef` and `responsibleEntityRefs` to refer to IDs in `entities`. `obligorRefs` identifies parties primarily responsible for repayment; a separate contingent guarantee belongs under `creditSupport`. A conduit issue may have both a pledge of loan payments to the trustee and an underlying pledge securing those payments. Record those separately. A rating's `targetRef`, if supplied, refers to an entity, issue or security ID according to its `scope`.

`financialReports` can point to a specific audit or unaudited report and period. Use `sourcesAndUses` for component lines, retaining the source labels and signs. Exclude subtotals and avoid listing a cost twice when it is included in a broader line. Financial or operating observations and comprehensive refunding, variable-rate and tender terms are outside this draft.

A companion can be a separate file or attached at the back of the official statement. When attached, print the notice above the data, include the data as selectable text, and give the OS file name as the source `path`.

## Dates, amounts, and missing values

- Use ISO `YYYY-MM-DD` dates. Use RFC 3339 for a timestamp only when the time and offset are known. Keep a filing's date and posting date separate from the bond's dated date and closing date. If the only dated-date term is “date of delivery,” use `datedDateBasis` without assuming an expected closing date is the actual dated date. `closing.status` distinguishes an expectation, a confirmed closing and a date reported without confirmation.
- Use JSON numbers. Money is USD in dollars, `4.25` is a rate of 4.25%, and a price of `101.911` means $101.911 per $100 of par. Use decimal arithmetic for comparisons where rounding matters.
- Omit unavailable optional properties. Use `false` only for a known negative; `other` means known but outside the listed categories. An optional `missingValues` map can explain an omission with a reason, a note and evidence when available. Its keys are [JSON Pointers](https://www.rfc-editor.org/rfc/rfc6901) to absent optional properties under existing parent objects, e.g. `/issues/0/continuingDisclosure/annualSchedule`. If sources conflict, cite both and explain the difference; do not silently choose one.
- `document.kind` describes the filing, `termsStatus` describes the series terms, and optional status fields on individual facts describe those facts. A final OS can contain estimated sources and uses and an expected closing date.

## Maturities, pricing and redemption

- Give each offered security an ID unique within its issue, even when two securities mature on the same date. `principalAmount` is the face amount of the offered security. `maturitySchedule.coverage` is `complete` only if all offered securities in the issue are included. A CUSIP9 may be recorded if available for use; a maturity date or CUSIP prefix is not a substitute for a security ID.
- Preserve the offering price and yield separately from the coupon. Record `yieldBasis` and `yieldToDate` only where established by the source, such as a footnote saying the issue is priced to a specified call date. Do not compute a reported yield from the coupon or assume that an unmarked yield is to maturity.
- `redemption.optionalCall` indicates whether any security in the series is subject to ordinary optional redemption. It can be `false` even when there is a sinking fund or contingent redemption. `provisions[].securityRefs` scopes a provision to the referenced securities in the same issue. Omit it only for a series-wide rule. Ordinary optional calls apply before stated maturity, even when the series-wide start date equals the maturity of an individual security.
- `mandatory_sinking_fund` provisions list pre-maturity installments. When the source shows the amount remaining at final maturity, record it as `principalDueAtMaturity` on the security. Do not add those installments or the final remainder to original par. A redemption `price` is expressed per $100 of principal, exclusive of any accrued interest identified separately.

## Evidence

`evidenceRefs` lists keys in the top-level `evidence` object. Cite the field's enclosing object or the table when its rows all share a locator; a security can cite additional evidence for its own terms. For a PDF, `pdfPageStart` and `pdfPageEnd` are 1-based, inclusive positions in the original PDF, counting cover pages. `printedPageLabel` and `section` can help a reader find the passage. For XML, give a path readable with the source file's namespace bindings; use unprefixed element names relative to the feed's default namespace and predicates when needed to distinguish elements.

## Conformance checks

The [validation script](../schema/README.md) runs the schema and the mechanical parts of these checks. Reviewing XML paths and cited passages remains manual. In addition to schema validation, check that:

1. Entity and issue IDs are unique within the companion, and security IDs are unique within each issue. All references resolve in their intended scope. Each missing-value pointer names an omitted optional property.
2. PDF page ranges are ordered and within the source document. XML paths identify the relevant element or group of elements. Review the cited passages against the recorded facts, especially the scope of calls, tax opinions and rating assignments.
3. For a complete maturity schedule with a comparable stated par amount, sum of original maturity principal equals issue par. Where a full sinking-fund schedule and final installment are disclosed, the pre-maturity installments plus the final installment equal that security's original principal. Installments in a sinking-fund schedule occur before the referenced security matures.
