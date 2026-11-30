"""Deterministic folio-assembly, polychrome plate, and footer-folio tests for ``geometor.byrne``."""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

from geometor.byrne.assemble import assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
BOOK_DIR = REPO_ROOT / "docsrc" / "coloured_euclid"
FOLIOS_DIR = REPO_ROOT / "resources" / "pickering_1847" / "folios"


def test_deterministic_assembly_parity() -> None:
    """Verify all 306 scans, 294 content folios, 34 polychrome plates, and 0 assembly diffs."""
    res = assemble_edition(REPO_ROOT, check=True)
    assert res["ok"] is True, f"Assembly drift or audit error: {res['diffs'][:10]} | {res['audit']}"
    assert res["diffs"] == []
    assert res["audit"]["total_scans"] == 306
    assert res["audit"]["content_folios"] == 294
    assert res["audit"]["non_content_folios"] == 12
    assert res["audit"]["unmapped_scans"] == []
    assert res["audit"]["missing_rst"] == []
    assert res["audit"]["missing_notes"] == []
    assert res["audit"]["missing_crops"] == []
    assert res["audit"]["missing_svgs"] == []
    assert res["synced_plates"] == 34
    assert res["synced_svgs"] == 34
    assert res["enriched_propositions"] == 165


def test_polychrome_plates_never_inverted() -> None:
    """Verify every 1847 Pickering polychrome plate remains full RGB on warm cream paper (never inverted)."""
    pngs = sorted(BOOK_DIR.rglob("*.g*.png"))
    assert len(pngs) == 34
    for png in pngs:
        with Image.open(png) as im:
            assert im.mode == "RGB", f"Plate {png} must stay RGB"
            arr = np.asarray(im, dtype=np.int16)
            sat = arr.max(axis=2) - arr.min(axis=2)
            assert int(sat.max()) > 40, f"Plate {png} lost polychrome saturation"
            # Check paper luminance (90th percentile brightness > 170 => NOT inverted to black!)
            lum = arr.mean(axis=2)
            p90 = float(np.percentile(lum, 90))
            assert p90 > 170.0, f"Plate {png} appears inverted (p90 luminance={p90:.1f})"

    # Every manifest explicitly pins invert_png=False
    manifests = sorted(FOLIOS_DIR.glob("[0-9][0-9][0-9][0-9].json"))
    assert len(manifests) == 34
    for jp in manifests:
        data = json.loads(jp.read_text(encoding="utf-8"))
        for g in data.get("graphics", []):
            assert g.get("invert_png") is False, f"Manifest {jp} must pin invert_png=False"


def test_zero_inline_folio_directives_and_zero_sketch_svgs() -> None:
    """Verify footer-only :folios: frontmatter, all 186 propositions enriched, and zero sketch SVGs."""
    inline_re = re.compile(r"^\.\.\s+folio::", re.MULTILINE)
    folios_hdr_re = re.compile(r"^:folios:\s*\d{4}", re.MULTILINE)

    checked = 0
    for rst in sorted(BOOK_DIR.rglob("*.rst")):
        rel = rst.relative_to(BOOK_DIR).as_posix()
        if rel.startswith("people/"):
            continue
        txt = rst.read_text(encoding="utf-8")
        assert not inline_re.search(txt), f"Inline .. folio:: remains in {rel}"
        assert folios_hdr_re.search(txt), f"Missing :folios: frontmatter in {rel}"
        checked += 1
    assert checked >= 640

    # Every proposition index.rst renders a byrne-eq-block visual demonstration
    prop_type_re = re.compile(r"^:type:\s*proposition\s*$", re.MULTILINE)
    prop_count = 0
    for rst in sorted(BOOK_DIR.rglob("index.rst")):
        txt = rst.read_text(encoding="utf-8")
        if prop_type_re.search(txt):
            assert ".. container:: byrne-eq-block" in txt, f"Missing byrne-eq-block in {rst}"
            prop_count += 1
    assert prop_count == 186

    # Zero sketch-like SVGs across docsrc/
    for svg in sorted((REPO_ROOT / "docsrc").rglob("*.svg")):
        txt = svg.read_text(encoding="utf-8", errors="ignore")
        n_circ = txt.count("<circle")
        n_poly = txt.count("<polygon")
        n_lines = txt.count("<path") + txt.count("<line")
        assert not (n_circ == 0 and n_poly == 0 and n_lines >= 40), f"Sketch-like SVG: {svg}"
