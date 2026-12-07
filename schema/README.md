# JSON Schema

[Version 0.1.0](0.1.0/companion.schema.json) uses [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12). Select the schema that matches the companion's `schemaVersion`. The schema is self-contained; its references resolve within the schema file.

Run a Draft 2020-12 validator with format checks enabled. For example, from the repository root with Python and `jsonschema[format]` installed:

```sh
python - <<'PY'
import json
from pathlib import Path
from jsonschema import Draft202012Validator

schema = json.loads(Path("schema/0.1.0/companion.schema.json").read_text())
record = json.loads(Path("examples/fleming-county-2024/companion.json").read_text())
Draft202012Validator.check_schema(schema)
Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER).validate(record)
PY
```

Schema validation checks structure and types. Check references, amounts, source locators and other record-wide rules separately using the [specification](../spec/README.md#conformance-checks). See the [worked examples](../examples/README.md) for complete records.
