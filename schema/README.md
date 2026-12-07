# JSON Schema and validation

> **Not a programmer? You don't need this page to take part.** The maintainer reviews every proposed change, and GitHub runs these checks automatically. If you have a companion to check, see [If you can't run the check yourself](#if-you-cant-run-the-check-yourself).

[Version 0.1.0](0.1.0/companion.schema.json) uses [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12). The schema is self-contained. Its `$id` is the address of the file at the release tag `v0.1.0`, which will resolve once that release is tagged.

## Check a companion

You need [Python](https://www.python.org/downloads/) 3.10 or newer. From the top folder of this repository, set up once:

```sh
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r scripts/requirements.txt
```

Then:

```sh
python scripts/validate.py path/to/companion.json    # your own file
python scripts/validate.py                           # schema and all examples
```

Each line says `ok` or `FAIL`, with the location of each problem. `/issues/0/parAmount` means the `parAmount` of the first series.

The check covers the schema and these [specification rules](../spec/README.md#conformance-checks): IDs are unique and references resolve, rating agencies are on the [shared list](../codelists/rating-agencies.csv), listed source files exist, page numbers are within the PDF, maturities add to par, sinking-fund installments add up, and fields listed as missing are real fields that are absent.

A companion printed in or embedded in its official statement marks that PDF with `includesCompanion`. The check then accepts it even if the PDF isn't saved beside the companion. To have page numbers checked as well, save the PDF in the same folder under the name given in `path`.

It does **not** check that values match the official statement, that cited pages support them, or XML paths. Review those by hand.

## If you can't run the check yourself

- **If the companion can be public:** open a pull request that adds it. GitHub runs the check and shows the result on the pull request. A missing PDF or a typo is easy to fix afterwards.
- **If it isn't public yet**, for example before an OS is final: send it to the maintainer (see the [README](../README.md#tell-us-whats-missing)) and ask for the check to be run.

Either way, a person still has to compare the values with the official statement.

## Changing the schema

1. Edit the schema, and update the specification, [field guide](../docs/field-guide.md) and examples to match.
2. Run `python scripts/validate.py`.
3. Open a pull request. GitHub runs the same check automatically.

Adding a rating agency is not a schema change. Add a row to the [code list](../codelists/README.md) instead.

The last line of the check, the self-test, feeds the validator deliberately broken records. If it fails, your change has stopped enforcing a rule. If that is intended, say so in the pull request and update the self-test in `scripts/validate.py`.

## For maintainers: require the check

The [workflow file](../.github/workflows/validate.yml) runs the check, but GitHub only **blocks** a failing change after this one-time setting:

1. In the repository on GitHub, open **Settings → Rules → Rulesets → New branch ruleset**.
2. Target the default branch and set enforcement to **Active**.
3. Turn on **Require a pull request before merging**. With a single maintainer, set required approvals to **0**, because you cannot approve your own pull request.
4. Turn on **Require status checks to pass** and add the check named `validate`. It appears in the list after it has run once.

Leave the bypass list empty if the rule should apply to maintainers too. Private repositories may need a paid GitHub plan for this feature.
