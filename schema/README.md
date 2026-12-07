If you are not familiar with programming or have never used github, please do not be intimidated.  You can skip this for now, know that any changes you propose will be reviewed by someone who does know about the information here and there are automated checks to make sure things remain sane.

# JSON Schema and validation

[Version 0.1.0](0.1.0/companion.schema.json) uses [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12). The schema is self-contained.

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

The check covers the schema and these [specification rules](../spec/README.md#conformance-checks): IDs are unique and references resolve, listed source files exist, page numbers are within the PDF, maturities add to par, sinking-fund installments add up, and fields listed as missing are absent.

It does **not** check that values match the official statement, that cited pages support them, or XML paths. Review those by hand.

## Changing the schema

1. Edit the schema, and update the specification, [field guide](../docs/field-guide.md) and examples to match.
2. Run `python scripts/validate.py`.
3. Open a pull request. GitHub runs the same check automatically.

The last line of the check, the self-test, feeds the validator deliberately broken records. If it fails, your change has stopped enforcing a rule. If that is intended, say so in the pull request and update the self-test in `scripts/validate.py`.

## For maintainers: require the check

The [workflow file](../.github/workflows/validate.yml) runs the check, but GitHub only **blocks** a failing change after this one-time setting:

1. In the repository on GitHub, open **Settings → Rules → Rulesets → New branch ruleset**.
2. Target the default branch and set enforcement to **Active**.
3. Turn on **Require a pull request before merging**. With a single maintainer, set required approvals to **0**, because you cannot approve your own pull request.
4. Turn on **Require status checks to pass** and add the check named `validate`. It appears in the list after it has run once.

Leave the bypass list empty if the rule should apply to maintainers too. Private repositories may need a paid GitHub plan for this feature.
