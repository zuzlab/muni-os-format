# Contributing to the Muni OS Format

We especially want to hear from people who issue, advise on, analyze, buy or underwrite municipal bonds. No programming is needed. You can help by naming a question that takes too long to answer, pointing to an offering that doesn't fit a proposed definition, or helping write a clearer example.

## Pick a way to contribute

| If you want to… | Start with… |
| --- | --- |
| Suggest a field, change a definition, or show a case the format misses | Open a GitHub issue using the **Specification proposal** template, or comment on an existing issue. |
| Ask what a field means or share feedback from using the draft | Open an issue or join the relevant discussion in the issue tracker. |
| Fix a typo, improve an explanation, or add a worked example | Open a pull request. If it would change the meaning of the specification, start with an issue so people can discuss it. |

## What makes a useful proposal?

1. **Describe the task.** Who needs the information, and what decision or comparison it would support.
2. **Show a source.** Link to a public statement or filing and point to the page, table, or section. Label an illustrative example as synthetic.
3. **Describe the proposed change.** If you can, say whether it applies to the document, the issue or series, or an individual security. Include units or a sample value if helpful. We can work out the JSON together.

For real offerings, cite the source filing and the relevant location. Share materials you have permission to contribute. Contributions intentionally submitted for inclusion are covered by the [repository license](LICENSE), as described in its contribution terms.

## Before a change is accepted

GitHub automatically checks every proposed change. It confirms that the schema and examples still follow the format's rules, that every reference and page number points somewhere real, and that maturities add up to par. If the check fails, the maintainer can help. To run it yourself, see [validation](schema/README.md).

For an example, link to the official statement on EMMA and, where possible, include a copy of the PDF beside the companion. Example companions need a `notice` and a `preparation` entry saying the project, not the issuer, prepared them. To add a rating agency, add a row to the [code list](codelists/README.md). Please don't contribute MSRB subscription feed files or other licensed datasets.

## Using GitHub

- [Create an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue) to start a conversation. Describe the problem in your own words; you can leave unfamiliar technical details blank.
- [Edit a file in your browser](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files) and propose the change in a pull request. Include the reason for the edit and link any related issue.
- [GitHub's Hello World tutorial](https://docs.github.com/en/get-started/start-your-journey/hello-world) explains branches and pull requests without requiring a command line.

Interested in helping maintain the project? See [Governance](GOVERNANCE.md#maintainers). See [Governance](GOVERNANCE.md) for how we consider changes and the [Code of conduct](CODE_OF_CONDUCT.md) for how we work together.
