# Owner decisions

A dated record of the decisions made for this repository, so the rules do not depend on anyone's memory of a conversation. Changing any entry needs the owner. An agent that finds a decision blocking a ticket stops and says so.

The owner made decisions 1 to 10 and 12 for all repositories that get the SDLC kit (on 2026-11-22; 4, 5 and 9 changed on 2026-11-27), and asked on 2026-12-02 to apply the kit here (jortega0033/sdlc-kit v1.4.0). Each row says who decided.

| # | Decision | Source | Date | Implemented in |
|---|---|---|---|---|
| 1 | The instructions, tooling and playbook live on the default branch (`main`). | decided by the owner | 2026-11-22 | `CLAUDE.md`, `.claude/`, `.github/` |
| 2 | Persona agents run automatically during ticket work and carry instructions tailored to this project. | decided by the owner | 2026-11-22 | `.claude/agents/`, `.claude/agency-agents/README.md`, `CLAUDE.md` "Agent roles" |
| 3 | Every open ticket is about app implementation; tooling is installed, not ticketed. | decided by the owner | 2026-11-22 | `.claude/`, `.github/`, `docs/` |
| 4 | Agents take tickets to a pull request and merge the small, low-risk ones themselves; anything critical (business, cost, security, dependencies, CI, agent configuration, hard decisions) waits for the owner's review. Only the owner releases. | decided by the owner | 2026-11-27 | `CLAUDE.md` "Merge rule", `.claude/skills/next-ticket/SKILL.md`, `docs/RELEASING.md` |
| 5 | No scheduler. Ticket work starts only on the owner's go signal (`/next-ticket`), because the repository is used to train AI models. Once started, a run goes on ticket after ticket without stopping. | decided by the owner | 2026-11-27 | `.claude/skills/next-ticket/SKILL.md` |
| 6 | A review gate hook blocks opening, readying or merging a pull request until the gate roles have run after the last code edit. | decided by the owner | 2026-11-22 | `.claude/hooks/role_gate.py`, `.claude/settings.json` |
| 7 | Loop Engineering stays at L1, report-only and unscheduled. | decided by the owner | 2026-11-22 | `LOOP.md`, `loop-constraints.md`, `loop-budget.md` |
| 8 | Continuous integration runs on Linux and Windows; the default branch requires a pull request and green checks. | decided by the owner | 2026-11-22 | `.github/workflows/ci.yml`; branch protection is a repository setting |
| 9 | Permission rules: documented commands and merges are allowed, and nothing asks first, so a started run is not interrupted. Denied: force pushes, pushes to the default branch, merges with `--admin`, `git reset --hard`, `git clean`, deleting the repository, releases and reads of secrets. | decided by the owner | 2026-11-27 | `.claude/settings.json` |
| 10 | Open decisions on tickets are settled with the ticket's stated default; where a ticket states none, the conservative option is taken and flagged in the issue. | decided by the owner | 2026-11-22 | The list below; the issues themselves |
| 11 | Nothing is installed on the owner's PC for this project: Python is already there. No third-party Python package is used, in the application or in tests. | recommended by the orchestrator, following the plan ("Python 3 standard-library HTTP, JSON, hashing and SQLite modules") | 2026-12-02 | `CLAUDE.md` "Commands", `.github/workflows/ci.yml` |
| 12 | The ten UI rules in `docs/ui-quality.md` are binding, and the `ui-ux-pro-max` and `unslop` skills are installed in the repository and used for UI work and for copy. | decided by the owner | 2026-11-22 | `docs/ui-quality.md`, `.claude/skills/` |
| 13 | Visual system: the Pipenzo Flow look tokens. | decided by the owner | 2026-11-23 | `venue_handover/static/tokens.css`, `docs/design-tokens.md` |
| 14 | Token rules 14-D1 to 14-D4. | 14-D1 use of yellow decided by the owner; how it is drawn, and 14-D2 to 14-D4, recommended by the orchestrator and adopted under the owner's delegation of 2026-11-23 | 2026-11-23 | `docs/design-tokens.md`; applied in UI tickets |

## Open ticket decisions settled by default (entry 10)

The plan leaves these open. Each is a recommendation by the orchestrator, adopted under entry 10 on 2026-12-02, and holds unless the owner changes it in the issue. None blocks a ticket.

| Issue | Decision | Default |
|---|---|---|
| all | Python versions | 3.12 and 3.13 in CI; the code uses nothing newer than 3.12. The plan says Python 3 only. |
| all | Package name | `venue_handover`, from the repository name. |
| all | Scope | One fictional venue (Birch Hall), one local data directory. Bookings, cloud sharing, remote teams, uploads and camera are outside the release, as the plan says. |
| #2 | Address and data directory | `http://127.0.0.1:8771`, changed with `--port`; `--data-dir` is required and has no default. The plan names neither. |
| #2 | Commands of the program | `init`, `serve` and `check`; `init` fills the fixtures and refuses a directory that already holds data. The plan only says "a documented command". |
| #2 | Demo path advice | The refusal message names an empty path such as `./demo-data` as an example. |
| #2 | Template editor | Local form with native controls to publish a new revision from an existing one; the plan asks for a local template editor without more detail. |
| #3 | Staff roles | Modelled roles only (opening volunteer, closing volunteer, coordinator), no accounts or sign-in; finalize records no person, as the plan says. |
| #3 | Busy timeout | 2 seconds, then a retryable contention response; the plan names no value. |
| #3 | Request size cap | 32 KiB per request; the plan says bounded without a number. |
| #4 | Evidence registry | A small set of original synthetic PNGs generated by a committed script, including IMG-CASE-01, with SHA-256 digests in a manifest. No third-party image. |
| #4 | Missing asset behaviour | Diagnostic in the page and report, snapshot fields unchanged; tested on a disposable copy of the data. |
| #5 | Comparison access | Computed on demand from the two saved snapshots, not stored. |
| #6 | Print view | Browser print of the report page with print CSS; no PDF library. |
| #7 | Offline check | Chrome with external traffic blocked on a disposable Linux demo directory; unrun checks are recorded as unrun. |
| none | Licence | MIT, already in the repository (`LICENSE`). No ticket changes it. |
