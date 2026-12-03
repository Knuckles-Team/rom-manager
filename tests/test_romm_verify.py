"""The romm_roms verify action returns a checksum verdict per ROM."""

import pytest

from rom_manager.romm.api import RommApi
from rom_manager.romm.tool_table import ROMM_TOOLS


class _Client(RommApi):
    def __init__(self, roms):
        self._roms = roms

    def list_roms(self, **_kw):
        return {"items": self._roms, "total": len(self._roms)}

    def get_rom(self, id):
        return next(r for r in self._roms if r["id"] == id)


ROMS = [
    {"id": 1, "name": "Alpha", "crc_hash": "AABB", "files": []},
    {"id": 2, "name": "Beta", "files": [{"md5_hash": "11", "sha1_hash": "22"}]},
    {"id": 3, "name": "Gamma", "crc_hash": "ff"},
]
REFERENCE = {
    "1": {"crc_hash": "aabb"},
    "Beta": {"md5_hash": "11", "sha1_hash": "99"},
}


def test_verify_is_a_romm_roms_action():
    actions = dict((n, a) for n, _t, _s, a in ROMM_TOOLS)["romm_roms"]
    assert actions["verify"] == "get_rom_checksum_verdicts"


@pytest.mark.spec("CONN-ROM-MANAGER-COMPETENCY-OPERATIONS-R001")
def test_verify_returns_a_verdict_per_rom():
    out = _Client(ROMS).get_rom_checksum_verdicts(reference=REFERENCE)
    by_id = {v["rom_id"]: v for v in out["verdicts"]}
    assert out["total"] == 3
    assert by_id[1]["verdict"] == "match"
    assert by_id[2]["verdict"] == "mismatch"
    assert by_id[2]["mismatches"] == {"sha1_hash": {"expected": "99", "actual": "22"}}
    assert by_id[3]["verdict"] == "unverified"
    assert out["counts"] == {"match": 1, "mismatch": 1, "unverified": 1}


def test_verify_limits_to_requested_rom_ids():
    out = _Client(ROMS).get_rom_checksum_verdicts(reference=REFERENCE, rom_ids=[2])
    assert [v["rom_id"] for v in out["verdicts"]] == [2]


def test_missing_stored_checksum_is_a_mismatch():
    out = _Client(ROMS).get_rom_checksum_verdicts(reference={"3": {"md5_hash": "00"}})
    assert out["verdicts"][2]["verdict"] == "mismatch"
