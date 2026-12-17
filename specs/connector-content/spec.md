# CONN-ROM-MANAGER-CONNECTOR-CONTENT — The connector serves its packaged content

Owner: rom-manager. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `rom-manager-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Delivery mapping

Component: rom-manager connector
Part: conn.media.rom-manager — rom-manager

Code: ../../rom_manager/__init__.py

## Why a new spec

Searched `specs/` of `rom-manager` with `git grep` for the terms of this spec. No other spec of this repository owns the capability, so this spec owns it.

## User Scenarios & Testing

### User Story 1 - Default content (Priority: P1)

The fleet operator and the engine rely on this behaviour of `rom-manager`: `pyproject.toml` declares `rom-manager-mcp` as the single `scion_sdk.connector` entry point. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `rom-manager` connector built from the default branch, **When** `tests/test_default_content_surfaces.py::test_default_content_surfaces` runs, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### User Story 2 - The pack extends only the core ontology (Priority: P1)

The fleet operator and the engine rely on this behaviour of ``: its pack adds terms under the core ontology and declares no second copy of a core term. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `` connector built from the default branch, **When** `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` runs, **Then** the served Turtle declares none of the listed core terms.

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.

## Requirements

- **FR-001**: Default content. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R001`.
- **FR-002**: The pack extends only the core ontology. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R002`.
- **FR-003**: ROM Library Specialist agent. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R006`.
- **FR-004**: Catalog publisher agent: publish catalog feeds and gamelists for handheld and console front ends. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R007`.
- **FR-005**: Conversion technician agent: convert and tidy local ROM files safely, naming them by their game codes. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R008`.
- **FR-006**: Library curator agent. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R009`.
- **FR-007**: Platform administrator agent: keep RomM healthy: configuration, exclusions and background tasks. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R010`.
- **FR-008**: Player support agent: help players with saves, states, devices and accounts without losing data. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R011`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R001`.
- **SC-002**: The served Turtle declares none of the listed core terms. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R002`.
- **SC-003**: The prompt `librarian_specialist` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R006`.
- **SC-004**: The prompt `rom-manager-catalog-publisher` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R007`.
- **SC-005**: The prompt `rom-manager-conversion-technician` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R008`.
- **SC-006**: The prompt `rom-manager-library-curator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R009`.
- **SC-007**: The prompt `rom-manager-platform-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R010`.
- **SC-008**: The prompt `rom-manager-player-support` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R011`.

## Assumptions

- The `rom-manager` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R001` | plan.md Production caller chain | T-001 | tests/test_default_content_surfaces.py::test_default_content_surfaces |
| FR-002 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R002` | plan.md Production caller chain | T-002 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-003 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R010` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-ROM-MANAGER-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The game library classes join with the classes other fleet connectors serve through the shared identities below. Each competency question joins this connector's classes with the classes served by at least two other fleet connectors.

### CQ-1 Which games in the library run on a system whose emulator and firmware the fleet also tracks?

- Join keys: the platform slug shared by the game system and the emulator host record
- OWL: Game onSystem GameSystem; GameSystem requiresFirmware Firmware
- SHACL: every game names exactly one game system
- UQL: SELECT ?g ?s WHERE { ?g a rom:Game ; rom:onSystem ?s }

The join properties the ontology declares for this question:

- `:onSystem` joins `:Game` onto the declared core class `core:GameSystem`.

### CQ-2 Which firmware files does a game system need, and which file stores hold them?

- Join keys: the firmware file name and platform slug
- OWL: GameSystem requiresFirmware Firmware
- SHACL: every firmware file names the game system it serves
- UQL: SELECT ?s ?f WHERE { ?s rom:requiresFirmware ?f }

The join properties the ontology declares for this question:

- `:requiresFirmware` joins `:GameSystem` onto `:Firmware`.

### CQ-3 Which collections group games that a media library or a download job also names?

- Join keys: the collection name and the game title
- OWL: Game inCollection GameCollection
- SHACL: every collection member is a game
- UQL: SELECT ?c ?g WHERE { ?g rom:inCollection ?c }

The join properties the ontology declares for this question:

- `:inCollection` joins `:Game` onto `:GameCollection`.
