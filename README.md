# Municipal Official Statement Format (Muni OS Format)

A common way to publish the key terms of a municipal bond so that people and software can read and compare them without retyping them from a PDF.

**Status: 0.1.0 draft.** We are looking for comments from people who work in municipal finance.

## What is it?

A **companion** is a small data file published alongside an official statement (OS), or included in it: printed at the back, or embedded in the PDF as an attached file. It records who repays the bonds, what backs repayment, when principal and interest are due, and when bonds can be redeemed early. Each fact points back to the page where the OS says it. Both people and software can read it.

For example, one maturity of the [Grapeview School District bonds](examples/README.md):

> $220,000 due December 1, 2019, with a 3% coupon, offered at a price of 104.247 to yield 2.28%.

appears in the companion as:

```json
{
  "id": "serial-2019",
  "principalAmount": 220000,
  "maturityDate": "2019-12-01",
  "couponRate": 3,
  "offeringPrice": 104.247,
  "offeringYield": 2.28
}
```

## Who is it for?

- **Issuers and municipal advisors** who want their terms read accurately. See [For issuers](docs/for-issuers.md).
- **Analysts and investors** who compare offerings.
- **Software developers** who build tools for either group.

We hope a companion will make official statements easier to analyze, and so more accessible to investors. That may help investors price bonds and lower borrowing costs. Neither effect has been tested for this format.

## What it is not

- It does **not** replace the official statement or the legal documents. If they differ, those documents govern. This is so even when the companion is included in the official statement. Every companion carries a [notice](docs/for-issuers.md#the-notice) saying so.
- It is **not** a regulatory filing, and using it does not satisfy any disclosure obligation.
- It is not affiliated with or endorsed by the MSRB, the SEC, or any other organization named in these pages.

Separately, the federal Financial Data Transparency Act of 2022 [directs the SEC to adopt data standards](https://www.nabl.org/resources/fdta) for information submitted to the MSRB. The [joint standards](https://www.sec.gov/newsroom/press-releases/2026-53-sec-establishes-joint-data-standards-required-under-financial-data-transparency-act-2022) those build on were adopted in 2026. This project is independent of that rulemaking.

## Start here

| Read first | What you'll find |
| --- | --- |
| [Field guide](docs/field-guide.md) | What a companion records, and why. No technical background needed. |
| [Examples](examples/README.md) | Four worked companions with their original statements. |
| [For issuers](docs/for-issuers.md) | Who prepares, checks and publishes a companion. |
| [Glossary](docs/glossary.md) | Plain-language meanings of the technical words used here. |

| Reference | What you'll find |
| --- | --- |
| [Specification](spec/README.md) | The detailed rules for writing and reading a companion. |
| [JSON Schema and validation](schema/README.md) | The machine-readable definition and how to check a file against it. |
| [Code lists](codelists/README.md) | Shared lists of allowed values, such as rating agencies. |
| [Contributing](CONTRIBUTING.md) | How to suggest a field, share an example, or edit a page. |
| [Changelog](CHANGELOG.md) | What changed in each version. |
| [Governance](GOVERNANCE.md) | How decisions are made and versions are numbered. |
| [Code of conduct](CODE_OF_CONDUCT.md) | What contributors can expect of each other. |

## Tell us what's missing

Start with one public official statement and one question you would want to answer from it. Point us to the page that contains the answer. A plain-language note is enough.

- **On GitHub:** open an issue (this needs a free account; see [Getting started with GitHub](https://docs.github.com/en/get-started)).
- **By email:** address to be added before public launch.

## License and acknowledgments

Original project materials are licensed under the [Apache License, Version 2.0](LICENSE). Source filings and other third-party materials retain their own terms. If you use or adapt the format, we'd appreciate a link back to this repository.

The Open Contracting Data Standard, Open Referral, GTFS, and the FINOS Common Domain Model informed how we organize the project. See [precedents](docs/precedents.md).
