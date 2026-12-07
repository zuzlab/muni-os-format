# Municipal Official Statement Format (Muni OS Format)

A common format for describing, reading, and comparing municipal bond terms without parsing PDFs.

The Municipal Official Statement Format (Muni OS Format) is an open format for publishing a machine-readable companion to a U.S. municipal bond official statement (OS). The companion lets issuers, municipal advisors, analysts, and software developers verify key terms against the original filing.

**Status: 0.1.0 draft.** The format describes who repays the bonds, what backs repayment, when principal and interest are due, and which securities can be redeemed early. A companion is designed to be published alongside the filing. It distinguishes preliminary from final terms and supports a single filing covering multiple series.

## Start here

| Page | What you'll find |
| --- | --- |
| [Specification](spec/README.md) | How to write and interpret a 0.1.0 companion. |
| [JSON Schema](schema/README.md) | The machine-readable definition and how to validate a record. |
| [Examples](examples/README.md) | Four worked companions with links to the original filings. |
| [Contributing](CONTRIBUTING.md) | How to suggest a field, share an example, or edit a page. |
| [Governance](GOVERNANCE.md) | How changes are discussed, reviewed, and published. |
| [Code of conduct](CODE_OF_CONDUCT.md) | What contributors can expect of each other. |
| [Standards that informed this project](docs/precedents.md) | Models for the repository layout and contribution process. |

## Help shape the first draft

Start with one public official statement and one question you would want to answer from it. Open an issue in this repository and point us to the page or section that contains the answer. A plain-language suggestion is enough. If you're new to the platform, see [Getting started with GitHub](https://docs.github.com/en/get-started).

Original project materials are licensed under the [Apache License, Version 2.0](LICENSE). Source filings and other third-party materials retain their own terms.

If you use or adapt the Muni OS Format, we’d appreciate a link back to this repository so others can find the specification and join the discussion.

## Acknowledgments

The Open Contracting Data Standard, Open Referral, the General Transit Feed Specification (GTFS), and the FINOS Common Domain Model informed how we organize the specification and invite people to propose, review, and test changes. See [repository and governance precedents](docs/precedents.md) for links to the source projects and the practices we adopted from each.
