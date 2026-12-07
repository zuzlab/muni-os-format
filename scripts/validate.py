#!/usr/bin/env python3
"""Check the schema and companion records.

    python scripts/validate.py                 # schema, all examples, self-tests
    python scripts/validate.py my-companion.json   # just your own record(s)

Exit status is 0 when everything passes and 1 otherwise.
"""
import copy
import csv
import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
    from pypdf import PdfReader
except ImportError:
    sys.exit("Missing libraries. Run: pip install -r scripts/requirements.txt")

ROOT = Path(__file__).resolve().parent.parent
FORMATS = Draft202012Validator.FORMAT_CHECKER


def load(path):
    def no_duplicates(pairs):
        keys = [k for k, _ in pairs]
        repeated = sorted({k for k in keys if keys.count(k) > 1})
        if repeated:
            raise ValueError(f"repeated field name(s): {', '.join(repeated)}")
        return dict(pairs)

    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)


def rating_agencies():
    with open(ROOT / "codelists/rating-agencies.csv", newline="", encoding="utf-8") as file:
        return {row["id"] for row in csv.DictReader(file)}


def where(parts):
    return "/" + "/".join(str(p) for p in parts)


def schema_errors(record):
    version = record.get("schemaVersion") if isinstance(record, dict) else None
    available = {p.parent.name: p for p in ROOT.glob("schema/*/companion.schema.json")}
    if version not in available:
        return [f"schemaVersion {version!r} is not one of: {', '.join(sorted(available))}"]
    validator = Draft202012Validator(load(available[version]), format_checker=FORMATS)
    return [f"{where(e.absolute_path)}: {e.message[:300]}" for e in validator.iter_errors(record)]


def evidence_refs(node, path=()):
    """Yield (location, id) for every evidenceRefs entry anywhere in the record."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "evidenceRefs":
                for ref in value:
                    yield where(path), ref
            else:
                yield from evidence_refs(value, path + (key,))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from evidence_refs(value, path + (index,))


def missing_entries(node, path=()):
    """Yield (location, object, key) for every entry in a "missing" object."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "missing" and isinstance(value, dict):
                for name in value:
                    yield where(path), node, name
            else:
                yield from missing_entries(value, path + (key,))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from missing_entries(value, path + (index,))


def property_names(schema):
    """Every property name defined anywhere in the schema."""
    names = set()
    if isinstance(schema, dict):
        names |= set(schema.get("properties", {}))
        for value in schema.values():
            names |= property_names(value)
    elif isinstance(schema, list):
        for value in schema:
            names |= property_names(value)
    return names


def conformance_errors(record, folder):
    """Record-wide rules from spec/README.md that JSON Schema cannot express."""
    errors = []

    def unique(ids, label):
        for item in sorted({i for i in ids if ids.count(i) > 1}):
            errors.append(f"{label} ID '{item}' is used more than once")

    def known(ref, ids, location):
        if ref is not None and ref not in ids:
            errors.append(f"{location}: '{ref}' does not match any ID")

    def total(amounts, expected, message):
        if abs(sum(amounts) - expected) > 0.005:
            errors.append(f"{message}: adds to {sum(amounts):,.2f}, expected {expected:,.2f}")

    entity_ids = [e["id"] for e in record["entities"]]
    issue_ids = [i["id"] for i in record["issues"]]
    unique(entity_ids, "Entity")
    unique(issue_ids, "Issue")
    sources = record["sources"]

    known(record["document"]["sourceId"], sources, "/document/sourceId")
    for related in record["document"].get("relatedDocuments", []):
        known(related["sourceId"], sources, "/document/relatedDocuments")
    for location, ref in evidence_refs(record):
        known(ref, record["evidence"], f"{location}/evidenceRefs")

    pages = {}
    for source_id, source in sources.items():
        if "path" not in source:
            continue
        file = folder / source["path"]
        if not file.is_file():
            # A companion copied out of the PDF that contains it may not have that PDF beside it.
            if not source.get("includesCompanion"):
                errors.append(f"/sources/{source_id}: file '{source['path']}' not found")
        elif file.suffix.lower() == ".pdf":
            try:
                pages[source_id] = len(PdfReader(file).pages)
            except Exception as problem:
                errors.append(f"/sources/{source_id}: cannot read PDF ({problem})")

    for evidence_id, locator in record["evidence"].items():
        known(locator["sourceId"], sources, f"/evidence/{evidence_id}/sourceId")
        start = locator.get("pdfPageStart")
        if start is None:
            continue
        end = locator.get("pdfPageEnd", start)
        count = pages.get(locator["sourceId"])
        if end < start:
            errors.append(f"/evidence/{evidence_id}: last page is before first page")
        if count and max(start, end) > count:
            errors.append(f"/evidence/{evidence_id}: page {max(start, end)} but the PDF has {count}")

    security_ids = []
    for number, issue in enumerate(record["issues"]):
        at = f"/issues/{number}"
        securities = issue.get("maturitySchedule", {}).get("securities", [])
        local = [s["id"] for s in securities]
        unique(local, f"{at} security")
        security_ids += local

        known(issue["issuerRef"], entity_ids, f"{at}/issuerRef")
        for ref in issue.get("obligorRefs", []):
            known(ref, entity_ids, f"{at}/obligorRefs")
        for pledge in issue.get("pledges", []):
            known(pledge.get("entityRef"), entity_ids, f"{at}/pledges")
        disclosure = issue.get("continuingDisclosure", {})
        for ref in disclosure.get("responsibleEntityRefs", []):
            known(ref, entity_ids, f"{at}/continuingDisclosure")
        for schedule in disclosure.get("annualSchedules", []):
            known(schedule["responsibleEntityRef"], entity_ids, f"{at}/continuingDisclosure/annualSchedules")
        for party in issue.get("dealParties", []):
            known(party.get("entityRef"), entity_ids, f"{at}/dealParties")
        for support in issue.get("creditSupport", []):
            known(support.get("providerRef"), entity_ids, f"{at}/creditSupport")
            for ref in support.get("securityRefs", []):
                known(ref, local, f"{at}/creditSupport")

        if issue.get("maturitySchedule", {}).get("coverage") == "complete" and "parAmount" in issue:
            total([s["principalAmount"] for s in securities], issue["parAmount"],
                  f"{at}: maturity principal does not match parAmount")

        by_id = {s["id"]: s for s in securities}
        installments = {}
        for provision in issue.get("redemption", {}).get("provisions", []):
            refs = provision.get("securityRefs", [])
            for ref in refs:
                known(ref, local, f"{at}/redemption")
            if provision["kind"] != "mandatory_sinking_fund" or len(refs) != 1 or refs[0] not in by_id:
                continue
            maturity = by_id[refs[0]]["maturityDate"]
            for row in provision["schedule"]:
                if row["date"] >= maturity:
                    errors.append(f"{at}: sinking-fund date {row['date']} is not before maturity {maturity}")
                installments.setdefault(refs[0], []).append(row["principal"])
        for ref, amounts in installments.items():
            security = by_id[ref]
            if "principalDueAtMaturity" in security:
                total(amounts + [security["principalDueAtMaturity"]], security["principalAmount"],
                      f"{at}: sinking fund plus final installment for '{ref}'")

    agencies = rating_agencies()
    for number, issue in enumerate(record["issues"]):
        for rating in issue.get("ratings", []):
            if rating["agencyId"] not in agencies:
                errors.append(f"/issues/{number}/ratings: agencyId '{rating['agencyId']}' is not in codelists/rating-agencies.csv")
            targets = {"issuer": entity_ids, "issue": issue_ids, "security": security_ids}
            if rating.get("scope") in targets:
                known(rating.get("targetRef"), targets[rating["scope"]], f"/issues/{number}/ratings")
    for report in record.get("financialReports", []):
        known(report["entityRef"], entity_ids, "/financialReports")

    known_names = property_names(load(ROOT / f"schema/{record['schemaVersion']}/companion.schema.json"))
    for location, owner, name in missing_entries(record):
        if name in owner:
            errors.append(f"{location}/missing: '{name}' is listed as missing but is present")
        elif name not in known_names:
            errors.append(f"{location}/missing: '{name}' is not a field in the schema")

    return errors


def check(record, folder):
    errors = schema_errors(record)
    # Record-wide rules assume a structurally valid record.
    return errors or conformance_errors(record, folder)


def self_test(path):
    """Deliberately broken copies of an example must be rejected.

    This catches a schema or checker change that quietly stops enforcing a rule.
    """
    good = load(path)

    def first_security(r):
        return r["issues"][0]["maturitySchedule"]["securities"][0]

    broken = {
        "unknown field": lambda r: r.update(surprise=1),
        "missing issues": lambda r: r.pop("issues"),
        "missing notice": lambda r: r.pop("notice"),
        "missing preparation": lambda r: r.pop("preparation"),
        "missing value that is present": lambda r: first_security(r).update(missing={"couponRate": {"reason": "not_found"}}),
        "missing value naming no field": lambda r: first_security(r).update(missing={"colour": {"reason": "not_found"}}),
        "unresolved deal party": lambda r: r["issues"][0]["dealParties"][0].update(entityRef="nobody"),
        "unknown rating agency": lambda r: r["issues"][0]["ratings"][0].update(agencyId="nobody"),
        "bad date": lambda r: first_security(r).update(maturityDate="02/01/2029"),
        "amount written as text": lambda r: first_security(r).update(principalAmount="60,000"),
        "missing evidence": lambda r: r["issues"][0].pop("evidenceRefs"),
        "unresolved evidence": lambda r: r["issues"][0].update(evidenceRefs=["nowhere"]),
        "unresolved issuer": lambda r: r["issues"][0].update(issuerRef="nobody"),
        "par does not add up": lambda r: r["issues"][0].update(parAmount=1),
        "page past end of PDF": lambda r: next(iter(r["evidence"].values())).update(pdfPageStart=9999),
    }
    failures = []
    for name, damage in broken.items():
        record = copy.deepcopy(good)
        damage(record)
        if not check(record, path.parent):
            failures.append(f"a record with '{name}' was accepted")
    return failures


def report(label, errors):
    print(f"{'FAIL' if errors else 'ok  '}  {label}")
    for error in errors:
        print(f"        {error}")
    return not errors


def main(arguments):
    # Without these libraries jsonschema silently skips format checks.
    missing = {"date", "date-time", "uri", "uri-reference"} - set(FORMATS.checkers)
    if missing:
        sys.exit(f"Format checks unavailable ({', '.join(sorted(missing))}). "
                 "Run: pip install -r scripts/requirements.txt")

    passed = True
    for schema in sorted(ROOT.glob("schema/*/companion.schema.json")):
        try:
            Draft202012Validator.check_schema(load(schema))
            errors = []
        except Exception as problem:
            errors = [str(problem).splitlines()[0]]
        passed &= report(schema.relative_to(ROOT), errors)
    if not passed:
        return 1

    paths = [Path(a) for a in arguments] or sorted(ROOT.glob("examples/*/companion.json"))
    if not paths:
        return int(not report("examples", ["no companion records found"]))
    for path in paths:
        try:
            errors = check(load(path), path.resolve().parent)
        except (OSError, ValueError) as problem:
            errors = [str(problem)]
        label = path.resolve()
        label = label.relative_to(ROOT) if label.is_relative_to(ROOT) else path
        passed &= report(label, errors)

    if not arguments and passed:
        sample = ROOT / "examples/fleming-county-2024/companion.json"
        passed &= report("self-test: broken records are rejected", self_test(sample))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
