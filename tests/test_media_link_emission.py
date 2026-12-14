"""CONN-ROM-MANAGER-CONNECTOR-CONTENT-R005: the ROM list carries the media-library-link key edge."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from typing import Any
from unittest.mock import MagicMock

import pytest
from scion_sdk.ingest import ContractSource
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.ingest.source_sync import SourceCheckpointState, SourceSyncRunner
from scion_sdk.links import (
    declaration_problem,
    get_contract,
    key_node_id,
    normalize_key,
)

from rom_manager.romm.api.api_client_roms import RommApiRoms

pytestmark = pytest.mark.spec("CONN-ROM-MANAGER-CONNECTOR-CONTENT-R005")

CONTRACT_NAME = "media-library-link"
# 1995-12-15T00:00:00Z and 1972-11-29T00:00:00Z in epoch milliseconds
RELEASED_1995 = 819_000_000_000
RELEASED_1972 = 80_000_000_000
# a year before 1000: the key year is no four digits
RELEASED_BEFORE_1000 = -40_000_000_000_000


def _rom(rom_id: int, name: str | None, released: Any) -> dict[str, Any]:
    rom: dict[str, Any] = {
        "id": rom_id,
        "name": name,
        "updated_at": "2026-01-01T00:00:00Z",
    }
    if released is not None:
        rom["metadatum"] = {"first_release_date": released}
    return rom


class _Session:
    def __init__(self, roms: list[dict[str, Any]]) -> None:
        client = RommApiRoms.__new__(RommApiRoms)
        client._get = MagicMock(return_value={"items": roms})
        self._client = client
        self._served = False

    async def call_tool(self, name: str, arguments: Any) -> Any:
        assert name == "romm_list_roms"
        if self._served:
            return {"items": []}
        self._served = True
        return self._client.list_roms()

    async def tool_is_read_only(self, name: str) -> bool:
        return True


class _Ingest:
    def __init__(self) -> None:
        self.changes: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.changes.append(changes)
        return SimpleNamespace(batch_digest="d" * 64)


class _Checkpoints:
    async def load(self, connector: str, source_id: str) -> Any:
        return SourceCheckpointState(connector=connector, source_id=source_id), 0

    async def store(self, state: Any, version: int) -> int:
        return version + 1


def _spec() -> Any:
    declaration = load_declaration("rom_manager")
    return next(s for s in declaration.sources if s.source_id == "rom-games")


def _sync(roms: list[dict[str, Any]]) -> tuple[Any, Any]:
    ingest = _Ingest()
    runner = SourceSyncRunner(
        connector="rom-manager-mcp",
        server="rom-manager-mcp",
        session=_Session(roms),
        ingest=ingest,
        checkpoints=_Checkpoints(),
        contract=ContractSource(digest="0" * 64),
    )
    report = asyncio.run(runner.sync(_spec(), mode="full"))
    return report, ingest


def test_the_declared_edge_names_the_contract_and_the_peer_role() -> None:
    spec = _spec()
    (edge,) = spec.edges
    assert (edge.contract, edge.role, edge.relationship) == (
        CONTRACT_NAME,
        "peer",
        "hasLinkKey",
    )
    assert declaration_problem(CONTRACT_NAME, "peer", spec.record_type) is None


def test_a_game_carries_the_key_the_contract_mints() -> None:
    report, ingest = _sync([_rom(1, "Chrono Trigger", RELEASED_1995)])
    contract = get_contract(CONTRACT_NAME)
    key = normalize_key(contract, "game|Chrono Trigger|1995")
    node = key_node_id(contract, key)
    (changes,) = ingest.changes
    assert [(r.source.id, r.target, r.relationship) for r in changes.relationships] == [
        ("1", node, "hasLinkKey")
    ]
    key_nodes = {e.id: e for e in changes.entities if e.node_type == "LinkKey"}
    assert key_nodes[node].properties == {"contract": CONTRACT_NAME, "key": key}
    assert report.link_refusals == 0


def test_title_folding_reaches_the_same_key_node() -> None:
    _, ingest = _sync(
        [
            _rom(1, "Chrono Trigger", RELEASED_1995),
            _rom(2, "  CHRONO TRIGGER! ", RELEASED_1995),
        ]
    )
    (changes,) = ingest.changes
    assert len(changes.relationships) == 2
    assert len({r.target for r in changes.relationships}) == 1


def test_a_game_with_no_title_or_release_date_takes_no_key() -> None:
    report, ingest = _sync([_rom(1, "Tetris", None), _rom(2, None, RELEASED_1995)])
    (changes,) = ingest.changes
    assert changes.relationships == ()
    assert report.link_refusals == 0
    assert report.submitted == 2


def test_an_unusable_key_is_refused_for_that_edge_only() -> None:
    report, ingest = _sync(
        [
            _rom(1, "Chrono Trigger", RELEASED_1995),
            _rom(2, "Chrono Trigger", RELEASED_BEFORE_1000),
        ]
    )
    assert report.state == "completed"
    assert report.link_refusals == 1
    assert [s.record_id for s in report.link_refusal_samples] == ["2"]
    assert report.link_refusal_samples[0].code == "LINK_KEY_INVALID"
    (changes,) = ingest.changes
    assert {r.source.id for r in changes.relationships} == {"1"}
    assert {e.id for e in changes.entities if e.node_type == "Game"} == {"1", "2"}


def test_the_served_resource_carries_the_contract_edge() -> None:
    import json

    from fastmcp import Client
    from scion_sdk.connector import build_server

    _, mcp = build_server("rom_manager", command_args=[])

    async def read() -> Any:
        async with Client(mcp) as client:
            return json.loads(
                (await client.read_resource("connector://resources"))[0].text
            )

    served = asyncio.run(read())
    source = next(s for s in served["sources"] if s["source_id"] == "rom-games")
    (edge,) = source["edges"]
    assert (edge["contract"], edge["role"], edge["relationship"]) == (
        CONTRACT_NAME,
        "peer",
        "hasLinkKey",
    )


def test_a_pre_1973_game_keys_on_its_own_year() -> None:
    _, ingest = _sync(
        [_rom(1, "Pong", RELEASED_1972), _rom(2, "Chrono Trigger", RELEASED_1995)]
    )
    contract = get_contract(CONTRACT_NAME)
    (changes,) = ingest.changes
    targets = {r.source.id: r.target for r in changes.relationships}
    assert targets == {
        "1": key_node_id(contract, normalize_key(contract, "game|Pong|1972")),
        "2": key_node_id(contract, normalize_key(contract, "game|Chrono Trigger|1995")),
    }
