"""P1 download list sanity (no downloads performed)."""

import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))


def test_p1_new_names_do_not_collide_with_p0():
    import download_p0
    import download_p1

    p0_names = {s["name"] for s in download_p0.SOURCES}
    new_names = [s["name"] for s in download_p1.P1_NEW]
    assert len(new_names) == len(set(new_names)), "duplicate P1_NEW names"
    assert not (set(new_names) & p0_names), "P1_NEW name collides with P0"


def test_p1_aliases_reference_existing_p0():
    import download_p0
    import download_p1

    p0_names = {s["name"] for s in download_p0.SOURCES}
    for spec in download_p1.P1_NEW:
        if "from" in spec:
            assert spec["from"] in p0_names


def test_p1_upgrades_target_existing_p0():
    import download_p0
    import download_p1

    p0_names = {s["name"] for s in download_p0.SOURCES}
    assert set(download_p1.P1_UPGRADES) <= p0_names
    assert any("rrc.cvc.uab.es" in v for v in download_p1.P1_UPGRADES.values())


def test_apply_p1_merges_cleanly():
    import copy

    import download_p0
    import download_p1

    snapshot = copy.deepcopy(download_p0.SOURCES)
    try:
        added = download_p1.apply_p1(download_p0)
        assert added, "P1 should add at least one source"
        names = [s["name"] for s in download_p0.SOURCES]
        assert len(names) == len(set(names))
        xl = next(s for s in download_p0.SOURCES if s["name"] == "docatlas_subset_xl")
        base = next(s for s in snapshot if s["name"] == "docatlas_subset")
        assert xl["cap"] > base["cap"] and xl["repo"] == base["repo"]
    finally:
        download_p0.SOURCES[:] = snapshot
