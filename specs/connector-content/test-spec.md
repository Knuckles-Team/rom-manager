# CONN-ROM-MANAGER-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-002 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R002` | `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` | The served Turtle declares none of the listed core terms. |
| T-003 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R006` | `tests/test_agent_rows.py` | The prompt `librarian_specialist` has exactly one row and the row names only tools the prompt holds. |
| T-004 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R007` | `tests/test_agent_rows.py` | The prompt `rom-manager-catalog-publisher` has exactly one row and the row names only tools the prompt holds. |
| T-005 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R008` | `tests/test_agent_rows.py` | The prompt `rom-manager-conversion-technician` has exactly one row and the row names only tools the prompt holds. |
| T-006 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R009` | `tests/test_agent_rows.py` | The prompt `rom-manager-library-curator` has exactly one row and the row names only tools the prompt holds. |
| T-007 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R010` | `tests/test_agent_rows.py` | The prompt `rom-manager-platform-administrator` has exactly one row and the row names only tools the prompt holds. |
| T-008 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R011` | `tests/test_agent_rows.py` | The prompt `rom-manager-player-support` has exactly one row and the row names only tools the prompt holds. |
| T-009 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R012` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R003`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.
- `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R004`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.
- `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R005`: `tests/test_media_link_emission.py::test_a_game_carries_the_key_the_contract_mints` — syncs ROM records through the SDK source sync and asserts the edge, the shared key node, the pre-1973 and modern release years, the absent key of an undated game and the per-edge refusal of an unusable year.
- `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R012`: `tests/test_tool_effects.py::test_every_served_tool_states_read_only_destructive_or_an_effect` — builds the real server and asserts every tool states its effect.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R003` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R003` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R004` | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R004` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R004` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R005` | n/a: the row reads one game record of the ROM list | n/a: the contract registry ships in the SDK | n/a: a sync reads each record once and keeps no shared state | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R005` (a refused key leaves the record and its other edges in the batch) | n/a: the key is a pure function of the record, so a replay mints the same node | n/a: the edge adds one normalizer call per game | n/a: the row holds no credential | n/a: the key field is additive and the edge is removed with the declaration |
| `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R006` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
| `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R014` | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R014` (a served tool that states no effect fails the proving test) | n/a: the row declares a static table; it holds no runtime state | n/a: the row declares a static table; it holds no runtime state | n/a: the declaration and the served tools are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R014` (the effect declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
