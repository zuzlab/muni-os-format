# Changelog

What changed in each version of the Muni OS Format. Version numbers follow the rules in [Governance](GOVERNANCE.md#version-numbers). Each release is also tagged in GitHub, with these notes.

## Unreleased: 0.1.0, first public draft

- A companion records the filing, the parties, each series and its maturities, redemption, security and pledges, ratings, credit support, tax treatment, continuing disclosure, sources and uses, and financial reports. Each fact points to its page in the official statement.
- Every companion has a `notice` saying the official statement controls, and a `preparation` entry saying who prepared it, its revision and date, and whether the issuer approved it.
- A companion can be a separate file, printed at the back of the official statement, or embedded in its PDF.
- Rating agencies come from a shared [code list](codelists/README.md) that can grow without a new schema version.
- [Validation](schema/README.md) checks the schema and record-wide rules, and runs on every pull request.
- Four worked [examples](examples/README.md).
