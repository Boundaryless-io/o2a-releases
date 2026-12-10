# [Software]: mapping onto O2A

O2A [version], [date]. Sources on the software: [schema, API documentation, export, interview].

## In short

[How far the software already supports O2A, and the three or four gaps that matter most.]

## The table

| O2A construct | Statements | In the software | Mapping | What is missing or in conflict |
|---|---|---|---|---|
| Configuration Artifact (seven kinds, states Draft, Validated, Iterated) | 3.1, 3.9 | [object, field] | equivalent / partial / missing / in conflict / not used | [detail] |
| Unit Type with hierarchy permissions and Node archetype | 5.1, 5.6, 5.7, 5.12 | | | |
| Node: Root, internal, external; the tree | 4.6 to 4.16 | | | |
| Offering, Offering Taxonomy Type, business equation | 8.1, 8.11, 8.12 | | | |
| Billable Interface version | 9.12 | | | |
| Contract and its states | 12.1, 12.6 to 12.14 | | | |
| [other constructs the organization uses] | | | | |

## Closed lists compared

| O2A list | O2A values | Values in the software | Translation |
|---|---|---|---|
| Contract states | Draft, Signed, Active, Terminated (a Purchase is never Signed, 12.12) | | |
| Offering states | Draft, Active, Deprecated, Retired (10.23) | | |

## What the software would need to honor

For each partial, missing or conflicting construct: the statements, and whether the formal model checks them (`model/o2a-map.json`, `coverage`), so that they can become automated tests.

## Choices left to the organization or the vendor

[For example: Unit Types as a field, a separate object or a template.]

## To clarify

- [question about the software]
