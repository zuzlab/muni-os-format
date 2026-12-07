# Code lists

Some fields take a value from a shared list kept here instead of in the schema. Adding an entry does not change the schema version.

| List | Used by |
| --- | --- |
| [Rating agencies](rating-agencies.csv) | `agencyId` in each rating |

## Updating a list

**Lists only grow.** Entries are never removed, renamed, or given a new meaning, so existing companions stay valid.

- **To add an entry,** [open an issue](https://github.com/zuzlab/muni-os-format/issues/new/choose) naming it and linking to an official statement that uses it, or open a pull request that adds a row at the end.
- **If a name changes,** update `name` and keep the old name in `also_known_as`.

### Before using `other`

`other` lets a companion use a rating from an agency that isn't listed yet; its printed name goes in the rating's `agency` field. Software can't reliably compare these ratings with others.

If you plan to use `other`, please open an issue to add the agency **before you publish the official statement or companion**. Additions are quick, and the companion can then use the agency's own ID.
