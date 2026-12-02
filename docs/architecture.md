# Implementer map

Status: **only the scaffold exists; no product behaviour.** Every Python module below is a one-line stub, `venue_handover/static/` holds only `tokens.css`, and the fixture folder, the evidence generator and the evidence images do not exist yet. This page maps the boundaries that [PROJECT-PLAN.md](PROJECT-PLAN.md) requires onto a module layout so that parallel tickets do not collide. It adds no requirement; the plan wins where they differ. The names are the orchestrator's proposal, fixed by the scaffold; a ticket that changes one corrects this page in the same pull request.

## Planned module map

| Boundary | Module | Owns | Parent ticket |
|---|---|---|---|
| Command line | `venue_handover/cli.py`, `venue_handover/__main__.py` | `--help`, `--version` and the `init`, `serve` and `check` commands | #2, #7 |
| Contracts | `venue_handover/contracts.py` | Request and response shapes, limits, condition rules, error codes | #2 |
| Storage | `venue_handover/store.py` | SQLite schema, transactions, command keys, init and fixture data | #2, #3 |
| Templates | `venue_handover/templates.py` | Stable room and item IDs, immutable template versions, publish | #2 |
| Rounds | `venue_handover/rounds.py` | Baseline and follow-up drafts, observations, revisions, finalize, snapshots | #3, #5 |
| Evidence | `venue_handover/evidence.py` | Bundled synthetic image registry, digests, alternative text, diagnostics | #4 |
| Evidence images | `venue_handover/evidence_assets/` | Bundled original synthetic PNGs, served only through the registry | #4 |
| Evidence generator | `tools/make_evidence.py` | Standard-library script that writes the PNGs and their manifest digests | #4 |
| Comparison | `venue_handover/compare.py` | Category contract, field deltas, normalized result from saved snapshots | #5 |
| Report | `venue_handover/report.py` | Printable handover from the comparison, evidence descriptors | #6 |
| HTTP | `venue_handover/server.py` | Loopback bind, request guards, routes, static assets | #2, #3, #5, #6 |
| Browser assets | `venue_handover/static/` | Handover list, room checklist, template selector, evidence preview, comparison, print view | #2, #3, #4, #5, #6 |
| Fixture | `venue_handover/fixtures/` | Birch Hall templates, observations and the evidence manifest with digests | #2, #4 |
| Test oracle | `tests/expected.py` | Hand-derived Birch Hall table of the plan as independent values | #2 to #7 |

Dependency direction: `cli` depends on `store` and `server`; `server` depends on `rounds`, `compare` and `report`; `report` on `compare` and `evidence`; `compare` on saved snapshots read through `store`; `rounds` on `templates`, `evidence` and `store`; `templates` and `evidence` on `contracts`. `contracts` imports nothing from the package. `tests/expected.py` imports nothing from the package.

## Freeze points

Parallel tickets rely on these shapes. A ticket that changes a frozen shape updates this page and every dependent ticket in the same pull request.

- **Request and response shapes, error codes, revision rule, transaction boundary and SQLite schema version 1**: ticket #2 writes them down here before #3 and #4 start in parallel.
- **Observation contract** (condition, count, reason, note, evidence key): #3 documents it so #4 builds against it.
- **Normalized comparison JSON**: named category keys, ordered rows, both snapshot references, before/after observations and evidence descriptors (#5), before #6 prints it.

## What is verified where

Python tests run locally and in CI on Linux and Windows. Races use separate SQLite connections. Browser, keyboard and print-preview checks are manual in Chrome with external traffic blocked unless a ticket states a headless run.
