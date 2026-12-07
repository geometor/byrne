"""Deterministic source-first assembly, polychrome plate, and footer-folio tests for ``geometor.byrne``."""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

import numpy as np
from PIL import Image

from geometor.byrne.assemble import assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
BOOK_DIR = REPO_ROOT / "docsrc" / "coloured_euclid"
EDITION_DIR = REPO_ROOT / "resources" / "pickering_1847"
FOLIOS_DIR = EDITION_DIR / "folios"


def test_deterministic_assembly_parity() -> None:
    """Verify all 306 scans, 294 content folios, 730 compiled outputs, and 0 assembly diffs."""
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
    assert res["collections_count"] == 8
    assert res["assembled_files"] == 730
    assert res["sources"] == {
        "en": 207,
        "summaries": 215,
        "notes": 214,
        "frontmatter": 18,
    }
    assert res["synced_plates"] == 34
    assert res["synced_svgs"] == 34
    assert res["enriched_propositions"] == 165

    # Verify --notes-only check mode also passes cleanly
    notes_res = assemble_edition(REPO_ROOT, check=True, notes_only=True)
    assert notes_res["ok"] is True
    assert notes_res["diffs"] == []


def test_resources_source_tree_purity_and_completeness() -> None:
    """Verify canonical sibling folders under ``resources/pickering_1847/`` are complete and clean."""
    expected_counts = {
        "en": 207,
        "summaries": 215,
        "notes": 214,
        "frontmatter": 18,
    }
    four_digit_re = re.compile(r"^\d{4}\.rst$")
    inline_folio_re = re.compile(r"^\.\.\s+folio::", re.MULTILINE)

    for folder, expected_count in expected_counts.items():
        sub = EDITION_DIR / folder
        assert sub.is_dir(), f"Missing canonical source folder: {sub}"
        files = sorted(sub.rglob("*.rst"))
        assert len(files) == expected_count, f"{folder}: expected {expected_count}, got {len(files)}"
        for rst_file in files:
            assert not four_digit_re.match(rst_file.name), (
                f"4-digit folio filename forbidden outside folios/: {rst_file}"
            )
            txt = rst_file.read_text(encoding="utf-8")
            assert not inline_folio_re.search(txt), f"Inline .. folio:: in source {rst_file}"

    # Generated Visual Demonstration blocks live strictly in folios/<NNNN>.rst, not duplicated in en/
    for en_file in sorted((EDITION_DIR / "en").rglob("*.rst")):
        assert "Pickering 1847 Visual Demonstration" not in en_file.read_text(encoding="utf-8"), (
            f"Generated demonstration duplicated in {en_file}"
        )

    # Generated provenance colophons are compiled dynamically, never duplicated in notes/
    for notes_file in sorted((EDITION_DIR / "notes").rglob("*.rst")):
        notes_txt = notes_file.read_text(encoding="utf-8")
        assert "Folio Audit Trail & Scholarly Provenance" not in notes_txt, (
            f"Legacy provenance table duplicated in {notes_file}"
        )
        assert ".. container:: provenance-colophon" not in notes_txt, (
            f"Generated provenance colophon duplicated in {notes_file}"
        )


def test_full_from_scratch_source_first_assembly(tmp_path: Path) -> None:
    """Verify 100% of ``docsrc/coloured_euclid/`` rebuilds byte-identically from ``resources/`` alone."""
    stage_res = tmp_path / "resources" / "pickering_1847"
    stage_res.mkdir(parents=True)
    shutil.copy2(EDITION_DIR / "structure_map.json", stage_res / "structure_map.json")

    for folder in ("en", "summaries", "notes", "frontmatter"):
        shutil.copytree(EDITION_DIR / folder, stage_res / folder)

    stage_folios = stage_res / "folios"
    stage_folios.mkdir()
    scan_re = re.compile(r"^\d{4}\.png$")
    for src_item in FOLIOS_DIR.iterdir():
        if not src_item.is_file():
            continue
        dst_item = stage_folios / src_item.name
        if scan_re.match(src_item.name):
            # Full 300-DPI scans are only checked for existence/path traceability during assembly
            dst_item.write_bytes(b"")
        else:
            shutil.copy2(src_item, dst_item)

    # Assemble completely from scratch into an empty docsrc/coloured_euclid/
    build_res = assemble_edition(tmp_path, check=False)
    assert build_res["ok"] is True, f"From-scratch build failed: {build_res['diffs'][:10]}"
    assert build_res["diffs"] == []
    assert build_res["collections_count"] == 8
    assert build_res["assembled_files"] == 730
    assert build_res["synced_plates"] == 34
    assert build_res["synced_svgs"] == 34
    assert build_res["enriched_propositions"] == 165

    # Idempotence: immediate --check must report 0 diffs
    check_res = assemble_edition(tmp_path, check=True)
    assert check_res["ok"] is True
    assert check_res["diffs"] == []

    # Byte-for-byte parity across every single file in docsrc/coloured_euclid/
    stage_book = tmp_path / "docsrc" / "coloured_euclid"
    built_files = sorted(p.relative_to(stage_book).as_posix() for p in stage_book.rglob("*") if p.is_file())
    repo_files = sorted(p.relative_to(BOOK_DIR).as_posix() for p in BOOK_DIR.rglob("*") if p.is_file())
    assert built_files == repo_files
    assert len(built_files) == 730
    for rel in built_files:
        assert (stage_book / rel).read_bytes() == (BOOK_DIR / rel).read_bytes(), (
            f"Byte mismatch in from-scratch rebuild: {rel}"
        )

    # Guardrail: unmanaged stray files in docsrc/coloured_euclid/ must be caught by --check
    stray = stage_book / "stray_unmanaged.rst"
    stray.write_text("stray\n", encoding="utf-8")
    stray_res = assemble_edition(tmp_path, check=True)
    assert stray_res["ok"] is False
    assert "unmanaged_output:docsrc/coloured_euclid/stray_unmanaged.rst" in stray_res["diffs"]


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


def _parse_rst_header(path: Path) -> tuple[dict[str, str], str, str, int]:
    """Return ``(frontmatter, h1, rubric, h1_underline_len)`` for an RST file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    meta: dict[str, str] = {}
    idx = 0
    while idx < len(lines):
        stripped = lines[idx].strip()
        if not stripped:
            if meta:
                break
            idx += 1
            continue
        if stripped.startswith(":") and ":" in stripped[1:]:
            k, v = stripped[1:].split(":", 1)
            meta[k.strip()] = v.strip()
            idx += 1
            continue
        break

    h1 = ""
    h1_ulen = 0
    rubric = ""
    for j in range(idx, min(len(lines) - 1, idx + 45)):
        cur = lines[j].strip()
        nxt = lines[j + 1].strip()
        if not h1 and cur and not cur.startswith((":", "..")) and nxt and set(nxt) <= {"="} and len(nxt) >= 3:
            h1 = cur
            h1_ulen = len(nxt)
        if not rubric and cur.startswith(".. rubric::"):
            rubric = cur[len(".. rubric::") :].strip()
    return meta, h1, rubric, h1_ulen


def test_primary_source_title_parity_and_provenance_colophon() -> None:
    """Enforce 1847 Pickering title parity across all containers, leaves, summaries, and notes."""
    expected_containers = {
        "index.rst": ("The First Six Books of the Elements of Euclid", "The First Six Books of Euclid"),
        "foundations/index.rst": ("Preliminaries", "Preliminaries"),
        "book-i/index.rst": ("Book I", "Book I"),
        "book-ii/index.rst": ("Book II", "Book II"),
        "book-iii/index.rst": ("Book III", "Book III"),
        "book-iv/index.rst": ("Book IV", "Book IV"),
        "book-v/index.rst": ("Book V", "Book V"),
        "book-vi/index.rst": ("Book VI", "Book VI"),
        "visual_encoding/index.rst": ("Pointer-Free Visual Pseudocode", "Visual Pseudocode"),
    }
    for rel, (expected_title, expected_bc) in expected_containers.items():
        meta, h1, rubric, ulen = _parse_rst_header(BOOK_DIR / rel)
        assert h1 == expected_title, f"{rel}: unexpected H1 {h1!r}"
        assert meta.get("title") == expected_title, f"{rel}: unexpected :title: {meta.get('title')!r}"
        assert meta.get("breadcrumb_title") == expected_bc, (
            f"{rel}: unexpected :breadcrumb_title: {meta.get('breadcrumb_title')!r}"
        )
        assert ulen >= len(h1), f"{rel}: H1 underline shorter than heading"
        assert rubric, f"{rel}: missing rubric"

    expected_non_props = {
        "foundations/title/index.rst": "Title Page & Dedication",
        "foundations/introduction/index.rst": "Introduction",
        "foundations/definitions/index.rst": "Book I Definitions",
        "foundations/postulates-axioms/index.rst": "Postulates & Axioms",
        "foundations/elucidations/index.rst": "Elucidations",
        "foundations/symbols/index.rst": "Symbols and Abbreviations",
        "foundations/corrigenda/index.rst": "Corrigenda",
        "book-ii/definitions/index.rst": "Book II Definitions",
        "book-iii/definitions/index.rst": "Book III Definitions",
        "book-iv/definitions/index.rst": "Book IV Definitions",
        "book-v/definitions/index.rst": "Book V Definitions",
        "book-v/axioms/index.rst": "Book V Axioms",
        "book-v/def-05/index.rst": "Book V, Definition V",
        "book-v/def-07/index.rst": "Book V, Definition VII",
        "book-v/def-13/index.rst": "Book V, Definition XIII",
        "book-v/def-15/index.rst": "Book V, Definition XV",
        "book-v/def-16/index.rst": "Book V, Definition XVI",
        "book-v/def-19-20/index.rst": "Book V, Definitions XIX–XX",
        "book-v/def-10-11-a/index.rst": "Book V, Definitions X, XI & A",
        "book-vi/definitions/index.rst": "Book VI Definitions",
    }
    for rel, expected_title in expected_non_props.items():
        meta, h1, rubric, ulen = _parse_rst_header(BOOK_DIR / rel)
        assert h1 == expected_title, f"{rel}: unexpected H1 {h1!r}"
        assert meta.get("title") == expected_title, f"{rel}: unexpected :title: {meta.get('title')!r}"
        assert meta.get("breadcrumb_title") == expected_title, (
            f"{rel}: unexpected :breadcrumb_title: {meta.get('breadcrumb_title')!r}"
        )
        assert ulen >= len(h1), f"{rel}: H1 underline shorter than heading"
        assert rubric, f"{rel}: missing rubric"

    prop_re = re.compile(r"^Proposition (?:I|II|III|IV|V|VI)\.(?:\d+|[A-K]) — (Problem|Theorem)$")
    roman_re = re.compile(r"^[IVXLCDM]+$")
    underline_re = re.compile(r"^[=\-~^\"+#*`]{3,}$")
    problems = 0
    theorems = 0
    summaries_checked = 0
    notes_checked = 0

    for rst in sorted(BOOK_DIR.rglob("*.rst")):
        rel = rst.relative_to(BOOK_DIR).as_posix()
        if rel.startswith("people/"):
            continue
        txt = rst.read_text(encoding="utf-8")
        lines = txt.splitlines()
        for i in range(len(lines) - 1):
            cur = lines[i].rstrip()
            nxt = lines[i + 1].strip()
            if cur and not cur.startswith((" ", ":", "..", "|", "*", "-")) and underline_re.match(nxt):
                assert len(nxt) >= len(cur), f"Short underline in {rel}:{i + 1}: {cur!r}"

        meta, h1, rubric, ulen = _parse_rst_header(rst)
        assert ":math:" not in h1, f":math: forbidden in H1 of {rel}: {h1!r}"
        assert ":math:" not in meta.get("title", ""), f":math: forbidden in :title: of {rel}"
        assert ulen >= len(h1), f"H1 underline shorter than heading in {rel}"

        for word in re.findall(r"\b[A-Z]{4,}\b", h1):
            assert roman_re.match(word), f"ALL-CAPS word {word!r} forbidden in H1 of {rel}: {h1!r}"

        if rst.name == "index.rst" and meta.get("type") == "proposition":
            match = prop_re.match(h1)
            assert match, f"Non-authentic proposition H1 in {rel}: {h1!r}"
            assert meta.get("title") == h1, f":title: mismatch in {rel}"
            assert meta.get("breadcrumb_title") == h1, f":breadcrumb_title: mismatch in {rel}"
            assert meta.get("excerpt"), f"Missing :excerpt: in {rel}"
            assert rubric, f"Missing rubric in {rel}"
            if match.group(1) == "Problem":
                problems += 1
            else:
                theorems += 1

        if rst.name == "summary.rst":
            assert h1.startswith("Summary — "), f"Non-standard summary H1 in {rel}: {h1!r}"
            assert meta.get("title") == h1, f"Summary :title: mismatch in {rel}"
            assert rubric, f"Summary missing topic rubric in {rel}"
            summaries_checked += 1

        if rst.name in ("commentary.rst", "notes.rst"):
            expected_prefix = "Commentary — " if rst.name == "commentary.rst" else "Notes — "
            assert h1.startswith(expected_prefix), f"Non-standard notes H1 in {rel}: {h1!r}"
            assert meta.get("title") == h1, f"Notes :title: mismatch in {rel}"
            assert rubric, f"Notes missing topic rubric in {rel}"
            assert ".. container:: provenance-colophon" in txt, f"Missing provenance-colophon in {rel}"
            assert "Folio Audit Trail & Scholarly Provenance" not in txt, (
                f"Legacy provenance table remains in {rel}"
            )
            notes_checked += 1

    assert problems == 48
    assert theorems == 138
    assert summaries_checked == 215
    assert notes_checked == 214

    # Preserve pre-existing docsrc/sources/ hygiene (no _stats.rst.inc)
    assert not (REPO_ROOT / "docsrc" / "sources" / "_stats.rst.inc").exists()
    assert "_stats.rst.inc" not in (REPO_ROOT / "docsrc" / "sources" / "index.rst").read_text(
        encoding="utf-8"
    )
