# How the format evolves

The Muni OS Format is an early-stage specification. The maintainer organizes issues, brings relevant people into the discussion, and publishes drafts. Issuers and their advisors bring the publishing perspective; analysts, investors, and tool builders bring the perspective of people who use the data.

## Propose, try, and document changes

- **Discuss the use case in public.** An issue should capture the question, source example, and proposed change. Link related conversations so later contributors can see why a decision was made.
- **Try meaningful changes on real cases.** When a proposal changes what records mean or how they can be used, seek feedback from someone who would produce the data and someone who would use it. Look for a second offering that would expose different assumptions. Documentation fixes can use a direct pull request.
- **Check before merging.** The automated [validation](schema/README.md) must pass before a change is accepted.
- **Record decisions and releases.** The maintainer summarizes decisions in the issue or pull request. When a version is published, release notes should say what changed, flag incompatibilities, and point to the corresponding specification, schema, and examples. Keep older published versions available for interpreting existing records.

## Decisions

Currently the project has one maintainer and as such the maintainer makes final decisions after public discussion, and records the reasons in the issue or pull request.  If you are interested in becoming a maintainer, please see [Governance](GOVERNANCE.md#maintainers).

## Version numbers

Versions have three parts: major.minor.patch.

- **0.x drafts:** any release may add, change or remove fields. Release notes in the [changelog](CHANGELOG.md) list what changed.
- **From 1.0:**
  - A **patch** release changes only documentation or examples.
  - A **minor** release adds optional fields or allowed values. Companions that were valid stay valid.
  - A **major** release is needed for anything that could make a valid companion invalid or change what a field means, such as removing or renaming a field, making a field required, or removing an allowed value.
- Adding an entry to a [code list](codelists/README.md) needs no new version.

## Maintainers

**Maintainer:** Seth Goldstein.

We would welcome more maintainers, especially people who work in municipal finance. If you're interested, open an issue or get in touch.

Anyone can start a proposal. Until the first version is published, the material in this repository is a working draft. See the [contributing guide](CONTRIBUTING.md) for how to join in.
