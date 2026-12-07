"""Deterministic 100% source-first assembler for Oliver Byrne's *Coloured Euclid* (1847).

Compiles the ENTIRE Digital Scriptorium Book Codex under ``docsrc/coloured_euclid/``
deterministically from canonical primary sources under ``resources/pickering_1847/``:

- ``structure_map.json``: Audits all 306 Pickering 1847 scans (294 visually transcribed
  content folios + 12 cover, blank, and Internet Archive boilerplate leaves) and
  declaratively generates all 8 ``.. collection::`` container ``index.rst`` pages
  (Book Root, Preliminaries, and Books I–VI).
- ``folios/``: 306 archival scans, 294 diplomatic ``<NNNN>.rst`` transcriptions +
  ``<NNNN>.notes.rst`` decision logs, 34 curated 1847 Chiswick Press full-RGB polychrome
  plates (``*.g1.png``, ``invert_png: false`` — **never inverted**), and 34 calibrated
  ``.euclid-graphic`` vector SVGs (``*.g1.svg``). Compiles live ``:byrne-*:`` visual
  demonstrations directly into all 165 non-showcase proposition pages and powers every
  auditable GitHub ``.. container:: provenance-colophon`` block.
- ``en/``: Primary English/Byrne unit sources (206 leaf units + ``visual_encoding``),
  preserving the 21 hand-wired interactive showcase plates, 7 Foundations leaves, and
  13 Book II–VI definition/axiom leaves while compiling the 165 visual demonstration
  blocks freshly from ``folios/<NNNN>.rst``.
- ``summaries/``: Universal ``summary.rst`` sources for the Book Root (``index.rst``),
  all 8 book/section containers, and all 206 leaf units (215 summaries).
- ``notes/``: Prose-only commentary and notes sources (without duplicated provenance
  colophons) for all 8 containers and all 206 leaf units (214 notes/commentaries), into
  which GitHub archival provenance colophons are freshly injected during assembly.
- ``frontmatter/``: Book-level reference apparatus (``concordance.rst``, ``glossary.rst``,
  and ``people/*.rst``).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_colophon,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout in monorepo
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_colophon,
    )

EDITION_SLUG = "pickering_1847"
BOOK_SLUG = "coloured_euclid"
GH_ORG = "geometor"
GH_REPO = "byrne"
GH_BRANCH = "main"

CONTAINER_DIRS: tuple[str, ...] = (
    "foundations",
    "book-i",
    "book-ii",
    "book-iii",
    "book-iv",
    "book-v",
    "book-vi",
    "visual_encoding",
)

_PROVENANCE_HEADING = "Folio Audit Trail & Scholarly Provenance"
_PROVENANCE_COLOPHON_MARKER = ".. container:: provenance-colophon"
_DEMO_HEADING = "Pickering 1847 Visual Demonstration"
_RECORD_HEADING = "Pickering 1847 Visual & Deductive Record"
_INLINE_FOLIO_RE = re.compile(r"^\.\.\s+folio::\s*(\d{4})\b", re.MULTILINE)
_HEADER_FOLIO_RE = re.compile(r"^:folio:\s*(\d{4})\b", re.MULTILINE)
_HEADER_FOLIOS_RE = re.compile(r"^:folios:\s*(.+)$", re.MULTILINE)
_HEADING_UNDERLINE_RE = re.compile(r"^[=\-~^\"+#`':.*]{2,}\s*$")
_TRANSITION_RE = re.compile(r"^[-=~*+^#_]{4,}\s*$")
_SYNTHETIC_FOLIO_TITLE_RE = re.compile(r"^Folio\s+\d{4}\b", re.IGNORECASE)


def _sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of ``path``."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _sync_file_text(
    path: Path,
    expected: str,
    *,
    check: bool,
    diffs: list[str],
    rel_root: Path,
) -> None:
    """Write ``expected`` to ``path`` or record a diff in ``check`` mode."""
    current = path.read_text(encoding="utf-8") if path.is_file() else None
    if current != expected:
        if check:
            diffs.append(f"text_drift:{path.relative_to(rel_root).as_posix()}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


def _sync_copied_file(
    src: Path,
    dst: Path,
    *,
    check: bool,
    diffs: list[str],
    rel_root: Path,
) -> None:
    """Copy ``src`` to ``dst`` byte-identically (never inverting polychrome plates)."""
    same = dst.is_file() and _sha256_file(src) == _sha256_file(dst)
    if not same:
        if check:
            diffs.append(f"asset_drift:{dst.relative_to(rel_root).as_posix()}")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


def _extract_ordered_folios(rst_text: str) -> list[str]:
    """Extract ordered unique 4-digit folio IDs from frontmatter or inline directives."""
    found: list[str] = []
    seen: set[str] = set()

    def _add(fid: str) -> None:
        if re.fullmatch(r"\d{4}", fid) and fid not in seen:
            seen.add(fid)
            found.append(fid)

    m_folios = _HEADER_FOLIOS_RE.search(rst_text)
    if m_folios:
        for tok in re.findall(r"\d{4}", m_folios.group(1)):
            _add(tok)
    for m in _INLINE_FOLIO_RE.finditer(rst_text):
        _add(m.group(1))
    m_single = _HEADER_FOLIO_RE.search(rst_text)
    if m_single:
        _add(m_single.group(1))
    return sorted(found)


def _extract_container_lead_folios(
    smap: dict[str, Any],
    en_dir: Path,
    container_rel: str,
) -> list[str]:
    """Resolve a container's lead folio IDs strictly from ``resources/`` (never ``docsrc/``)."""
    for spec in smap.get("collections", []):
        if not isinstance(spec, dict):
            continue
        spec_path = str(spec.get("path") or "").strip().strip("/")
        if spec_path != container_rel:
            continue
        meta = spec.get("meta") if isinstance(spec.get("meta"), dict) else {}
        found: list[str] = []
        for raw_val in (
            meta.get("folios"),
            meta.get("folio"),
            spec.get("folios"),
            spec.get("folio"),
        ):
            if raw_val:
                found.extend(re.findall(r"\d{4}", str(raw_val)))
        if found:
            return sorted(set(found))

    en_src = en_dir / f"{container_rel}.rst"
    if en_src.is_file():
        return _extract_ordered_folios(en_src.read_text(encoding="utf-8"))
    return []


def _clean_folio_body_for_container(raw_rst: str) -> str:
    """Strip synthetic Folio headings and convert nested section titles for container embedding."""
    lines = raw_rst.splitlines()
    out: list[str] = []
    idx = 0

    # Skip leading field list or blank lines
    while idx < len(lines) and (not lines[idx].strip() or lines[idx].startswith(":")):
        idx += 1

    # Strip leading synthetic `Folio NNNN ...` heading + underline
    if (
        idx + 1 < len(lines)
        and _SYNTHETIC_FOLIO_TITLE_RE.match(lines[idx].strip())
        and _HEADING_UNDERLINE_RE.match(lines[idx + 1].strip())
    ):
        idx += 2
        while idx < len(lines) and not lines[idx].strip():
            idx += 1

    # Strip leading `.. rubric::` running header (already shown at proposition top)
    if idx < len(lines) and lines[idx].strip().startswith(".. rubric::"):
        idx += 1
        while idx < len(lines) and not lines[idx].strip():
            idx += 1

    # Strip any inline `.. folio::` blocks and neutralize nested section headings
    while idx < len(lines):
        line = lines[idx]
        if re.match(r"^\.\.\s+folio::\b", line.strip()):
            idx += 1
            while idx < len(lines) and (lines[idx].startswith("   ") or not lines[idx].strip()):
                if not lines[idx].strip():
                    idx += 1
                    break
                idx += 1
            continue
        # Convert any inner heading + underline into bold text (section titles are illegal inside .. container::)
        if (
            idx + 1 < len(lines)
            and line.strip()
            and not line.startswith(" ")
            and not line.startswith("|")
            and not line.startswith("..")
            and _HEADING_UNDERLINE_RE.match(lines[idx + 1].strip())
            and len(lines[idx + 1].strip()) >= max(2, len(line.strip()) - 2)
        ):
            out.append(f"**{line.strip()}**")
            out.append("")
            idx += 2
            continue
        # Transitions (----) are illegal inside .. container::
        if _TRANSITION_RE.match(line.strip()):
            out.append("")
            idx += 1
            continue
        out.append(line)
        idx += 1

    text = "\n".join(out).strip()
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def _build_demo_section(records: list[FolioRecord], folios_dir: Path) -> str:
    """Assemble a ``Pickering 1847 Visual Demonstration`` container from folio RST files."""
    chunks: list[str] = []
    for rec in records:
        rst_path = getattr(rec, "rst_path", None) or (folios_dir / f"{rec.folio_id}.rst")
        if not rst_path.is_file():
            continue
        body = _clean_folio_body_for_container(rst_path.read_text(encoding="utf-8"))
        if body:
            chunks.append(body)
    joined = "\n\n".join(chunks).strip()
    if not joined:
        return ""
    indented = "\n".join(f"   {ln}" if ln.strip() else "" for ln in joined.splitlines())
    return (
        f"{_DEMO_HEADING}\n"
        f"{'-' * len(_DEMO_HEADING)}\n\n"
        f".. container:: byrne-eq-block\n\n"
        f"{indented}\n"
    )


def _inject_or_replace_demo_section(rst_text: str, demo_section: str) -> str:
    """Insert or idempotently replace ``Pickering 1847 Visual Demonstration`` before Record."""
    if not demo_section or _RECORD_HEADING not in rst_text:
        return rst_text

    record_marker = f"\n{_RECORD_HEADING}\n"
    demo_marker = f"\n{_DEMO_HEADING}\n"
    if demo_marker in rst_text and record_marker in rst_text:
        head, tail = rst_text.split(demo_marker, 1)
        _, after_record = tail.split(record_marker, 1)
        return f"{head.rstrip()}\n\n{demo_section.rstrip()}\n\n{_RECORD_HEADING}\n{after_record}"

    head, after_record = rst_text.split(record_marker, 1)
    return f"{head.rstrip()}\n\n{demo_section.rstrip()}\n\n{_RECORD_HEADING}\n{after_record}"


def _update_notes_provenance(notes_text: str, provenance_block: str) -> str:
    """Replace or append the auditable GitHub archival provenance colophon."""
    cleaned_block = provenance_block.strip()
    for heading in (_PROVENANCE_COLOPHON_MARKER, _PROVENANCE_HEADING):
        marker = f"\n{heading}\n"
        if marker in notes_text:
            head = notes_text.split(marker, 1)[0].rstrip()
            return f"{head}\n\n{cleaned_block}\n"
        if notes_text.startswith(f"{heading}\n"):
            return f"{cleaned_block}\n"
    return f"{notes_text.rstrip()}\n\n{cleaned_block}\n"


def _count_source_files(res_dir: Path) -> dict[str, int]:
    """Count RST source files across canonical sibling source folders."""
    counts: dict[str, int] = {}
    for folder in ("en", "summaries", "notes", "frontmatter"):
        sub = res_dir / folder
        counts[folder] = sum(1 for _ in sub.rglob("*.rst")) if sub.is_dir() else 0
    return counts


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    check: bool = False,
    notes_only: bool = False,
) -> dict[str, Any]:
    """Deterministically compile 100% of ``docsrc/coloured_euclid/`` from ``resources/pickering_1847/``.

    Args:
        repo_root: Repository root directory (defaults to package ancestor).
        check: If ``True``, verify full parity without modifying any files.
        notes_only: If ``True``, compile/verify only commentary and notes tracks.

    Returns:
        Structured summary dictionary consumed by ``publish assemble``.
    """
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root is not None
        else Path(__file__).resolve().parents[3]
    )
    res_dir = root / "resources" / EDITION_SLUG
    folios_dir = res_dir / "folios"
    en_dir = res_dir / "en"
    summaries_dir = res_dir / "summaries"
    notes_dir = res_dir / "notes"
    frontmatter_dir = res_dir / "frontmatter"
    docsrc = root / "docsrc"
    book_dir = docsrc / BOOK_SLUG

    audit = audit_edition_structure(res_dir)
    smap = load_structure_map(res_dir)
    folios_map: dict[str, Any] = smap.get("folios", {}) if isinstance(smap, dict) else {}

    diffs: list[str] = []
    units_summary: list[dict[str, Any]] = []
    expected_outputs: set[Path] = set()
    synced_plates = 0
    synced_svgs = 0
    enriched_propositions = 0

    record_cache: dict[str, FolioRecord] = {}

    def _get_record(fid: str) -> FolioRecord:
        if fid not in record_cache:
            rst_path = folios_dir / f"{fid}.rst"
            record_cache[fid] = parse_folio_rst(
                rst_path,
                structure_entry=folios_map.get(fid, {}),
            )
        return record_cache[fid]

    # 1. Compile all declarative `.. collection::` container pages from structure_map.json
    if not notes_only:
        collections = assemble_collection_containers(res_dir, book_dir, write=not check)
        for c_info in collections:
            target = Path(c_info["target"]).resolve()
            expected_outputs.add(target)
            if check and c_info.get("changed"):
                diffs.append(f"collection_drift:{target.relative_to(root).as_posix()}")
    else:
        collections = []

    # 2. Build unit -> sorted content folio IDs from structure_map.json
    unit_to_folios: dict[str, list[str]] = {}
    for fid, meta in sorted(folios_map.items()):
        if not isinstance(meta, dict) or meta.get("status") != "content":
            continue
        unit_rel = str(meta.get("unit") or "").strip()
        if unit_rel:
            unit_to_folios.setdefault(unit_rel, []).append(fid)
    # Folio 0026 bridges end of Definitions and start of Postulates & Axioms
    if "0026" not in unit_to_folios.get("foundations/postulates-axioms", []):
        unit_to_folios.setdefault("foundations/postulates-axioms", []).insert(0, "0026")
        unit_to_folios["foundations/postulates-axioms"] = sorted(
            set(unit_to_folios["foundations/postulates-axioms"])
        )

    # 3. Sync all 34 polychrome plates (.g1.png, UN-INVERTED) & 34 paired .g1.svg vectors
    if not notes_only:
        for jp in sorted(folios_dir.glob("[0-9][0-9][0-9][0-9].json")):
            manifest = json.loads(jp.read_text(encoding="utf-8"))
            unit_rel = str(manifest.get("unit") or "").strip()
            if not unit_rel:
                continue
            target_dir = book_dir / unit_rel
            for gfx in manifest.get("graphics", []):
                crop_name = str(gfx.get("file") or gfx.get("crop_file") or "").strip()
                svg_name = str(gfx.get("svg_file") or "").strip()
                if crop_name and gfx.get("publish_png", True):
                    src_png = folios_dir / crop_name
                    if src_png.is_file():
                        # CRITICAL: Byrne 1847 plates are full-RGB polychrome — NEVER invert!
                        dst_png = target_dir / crop_name
                        _sync_copied_file(
                            src_png,
                            dst_png,
                            check=check,
                            diffs=diffs,
                            rel_root=root,
                        )
                        expected_outputs.add(dst_png.resolve())
                        synced_plates += 1
                if svg_name:
                    src_svg = folios_dir / svg_name
                    if src_svg.is_file():
                        dst_svg = target_dir / svg_name
                        _sync_copied_file(
                            src_svg,
                            dst_svg,
                            check=check,
                            diffs=diffs,
                            rel_root=root,
                        )
                        expected_outputs.add(dst_svg.resolve())
                        synced_svgs += 1

    # 4. Compile all 206 leaf units (foundations/* + book-i..vi/*) from resources/
    for unit_rel, fids in sorted(unit_to_folios.items()):
        unit_dir = book_dir / unit_rel
        records = [_get_record(fid) for fid in fids if (folios_dir / f"{fid}.rst").is_file()]

        if not notes_only:
            # Primary track: en/<unit_rel>.rst + folios/<NNNN>.rst visual demonstration -> index.rst
            en_src = en_dir / f"{unit_rel}.rst"
            if not en_src.is_file():
                diffs.append(f"missing_source:{en_src.relative_to(root).as_posix()}")
            else:
                raw_idx = en_src.read_text(encoding="utf-8")
                updated_idx = raw_idx
                if _RECORD_HEADING in updated_idx and records:
                    demo_sec = _build_demo_section(records, folios_dir)
                    if demo_sec:
                        updated_idx = _inject_or_replace_demo_section(updated_idx, demo_sec)
                        enriched_propositions += 1
                migrated_idx = migrate_inline_folios_to_frontmatter(
                    updated_idx,
                    explicit_folios=fids,
                )
                idx_dst = unit_dir / "index.rst"
                _sync_file_text(idx_dst, migrated_idx, check=check, diffs=diffs, rel_root=root)
                expected_outputs.add(idx_dst.resolve())

            # Summary track: summaries/<unit_rel>.rst -> summary.rst
            sum_src = summaries_dir / f"{unit_rel}.rst"
            if not sum_src.is_file():
                diffs.append(f"missing_source:{sum_src.relative_to(root).as_posix()}")
            else:
                raw_sum = sum_src.read_text(encoding="utf-8")
                migrated_sum = migrate_inline_folios_to_frontmatter(
                    raw_sum,
                    explicit_folios=fids,
                )
                sum_dst = unit_dir / "summary.rst"
                _sync_file_text(sum_dst, migrated_sum, check=check, diffs=diffs, rel_root=root)
                expected_outputs.add(sum_dst.resolve())

        # Commentary track: notes/<unit_rel>.rst + generated provenance colophon -> commentary.rst
        comm_src = notes_dir / f"{unit_rel}.rst"
        if not comm_src.is_file():
            diffs.append(f"missing_source:{comm_src.relative_to(root).as_posix()}")
        else:
            raw_comm = comm_src.read_text(encoding="utf-8")
            migrated_comm = migrate_inline_folios_to_frontmatter(
                raw_comm,
                explicit_folios=fids,
            )
            if records:
                prov_colophon = render_provenance_colophon(
                    records,
                    repo_root=root,
                    gh_org=GH_ORG,
                    gh_repo=GH_REPO,
                    gh_branch=GH_BRANCH,
                    unit_rel_docsrc=f"{BOOK_SLUG}/{unit_rel}",
                )
                updated_comm = _update_notes_provenance(migrated_comm, prov_colophon)
            else:
                updated_comm = migrated_comm
            comm_dst = unit_dir / "commentary.rst"
            _sync_file_text(comm_dst, updated_comm, check=check, diffs=diffs, rel_root=root)
            expected_outputs.add(comm_dst.resolve())

        units_summary.append({"unit": unit_rel, "folios": fids})

    # 5. Compile the 8 book/section container tracks from resources/
    for c_rel in CONTAINER_DIRS:
        c_dir = book_dir / c_rel
        lead_folios = _extract_container_lead_folios(smap, en_dir, c_rel)

        if not notes_only:
            # Non-collection section primary page (e.g. visual_encoding/index.rst)
            c_en_src = en_dir / f"{c_rel}.rst"
            if c_en_src.is_file():
                raw_c_en = c_en_src.read_text(encoding="utf-8")
                explicit_en = _extract_ordered_folios(raw_c_en) or lead_folios
                migrated_c_en = (
                    migrate_inline_folios_to_frontmatter(raw_c_en, explicit_folios=explicit_en)
                    if explicit_en
                    else raw_c_en
                )
                c_idx_dst = c_dir / "index.rst"
                _sync_file_text(c_idx_dst, migrated_c_en, check=check, diffs=diffs, rel_root=root)
                expected_outputs.add(c_idx_dst.resolve())

            # Container summary: summaries/<c_rel>.rst -> <c_rel>/summary.rst
            c_sum_src = summaries_dir / f"{c_rel}.rst"
            if not c_sum_src.is_file():
                diffs.append(f"missing_source:{c_sum_src.relative_to(root).as_posix()}")
            else:
                raw_c_sum = c_sum_src.read_text(encoding="utf-8")
                explicit_sum = _extract_ordered_folios(raw_c_sum) or lead_folios
                migrated_c_sum = (
                    migrate_inline_folios_to_frontmatter(raw_c_sum, explicit_folios=explicit_sum)
                    if explicit_sum
                    else raw_c_sum
                )
                c_sum_dst = c_dir / "summary.rst"
                _sync_file_text(c_sum_dst, migrated_c_sum, check=check, diffs=diffs, rel_root=root)
                expected_outputs.add(c_sum_dst.resolve())

        # Container notes: notes/<c_rel>.rst + generated provenance colophon -> <c_rel>/notes.rst
        c_notes_src = notes_dir / f"{c_rel}.rst"
        if not c_notes_src.is_file():
            diffs.append(f"missing_source:{c_notes_src.relative_to(root).as_posix()}")
        else:
            raw_notes = c_notes_src.read_text(encoding="utf-8")
            explicit_notes = _extract_ordered_folios(raw_notes) or lead_folios
            migrated_notes = (
                migrate_inline_folios_to_frontmatter(raw_notes, explicit_folios=explicit_notes)
                if explicit_notes
                else raw_notes
            )
            recs = [
                _get_record(fid) for fid in explicit_notes if (folios_dir / f"{fid}.rst").is_file()
            ]
            if recs:
                prov = render_provenance_colophon(
                    recs,
                    repo_root=root,
                    gh_org=GH_ORG,
                    gh_repo=GH_REPO,
                    gh_branch=GH_BRANCH,
                    unit_rel_docsrc=f"{BOOK_SLUG}/{c_rel}",
                )
                migrated_notes = _update_notes_provenance(migrated_notes, prov)
            c_notes_dst = c_dir / "notes.rst"
            _sync_file_text(c_notes_dst, migrated_notes, check=check, diffs=diffs, rel_root=root)
            expected_outputs.add(c_notes_dst.resolve())

    # 6. Compile book-root summary and book frontmatter/apparatus pages from resources/
    if not notes_only:
        root_sum_src = summaries_dir / "index.rst"
        if not root_sum_src.is_file():
            diffs.append(f"missing_source:{root_sum_src.relative_to(root).as_posix()}")
        else:
            raw_root_sum = root_sum_src.read_text(encoding="utf-8")
            explicit_root_sum = _extract_ordered_folios(raw_root_sum)
            migrated_root_sum = (
                migrate_inline_folios_to_frontmatter(
                    raw_root_sum, explicit_folios=explicit_root_sum
                )
                if explicit_root_sum
                else raw_root_sum
            )
            root_sum_dst = book_dir / "summary.rst"
            _sync_file_text(root_sum_dst, migrated_root_sum, check=check, diffs=diffs, rel_root=root)
            expected_outputs.add(root_sum_dst.resolve())

        if not frontmatter_dir.is_dir():
            diffs.append(f"missing_source:{frontmatter_dir.relative_to(root).as_posix()}")
        else:
            for fm_src in sorted(frontmatter_dir.rglob("*.rst")):
                rel_fm = fm_src.relative_to(frontmatter_dir)
                raw_fm = fm_src.read_text(encoding="utf-8")
                explicit_fm = _extract_ordered_folios(raw_fm)
                rendered_fm = (
                    migrate_inline_folios_to_frontmatter(raw_fm, explicit_folios=explicit_fm)
                    if explicit_fm
                    else raw_fm
                )
                fm_dst = book_dir / rel_fm
                _sync_file_text(fm_dst, rendered_fm, check=check, diffs=diffs, rel_root=root)
                expected_outputs.add(fm_dst.resolve())

        # 7. Guarantee 100% source-first ownership: zero unmanaged files in docsrc/coloured_euclid/
        if book_dir.is_dir():
            for existing in sorted(p for p in book_dir.rglob("*") if p.is_file()):
                if existing.resolve() not in expected_outputs:
                    diffs.append(f"unmanaged_output:{existing.relative_to(root).as_posix()}")

    # 8. Update resources/folio_reviews.json statuses when all folios are verified
    reviews_path = root / "resources" / "folio_reviews.json"
    if not check and reviews_path.is_file():
        reviews = json.loads(reviews_path.read_text(encoding="utf-8"))
        changed = False
        for fid, meta in sorted(folios_map.items()):
            key = f"{EDITION_SLUG}/{fid}"
            if not isinstance(meta, dict) or key not in reviews:
                continue
            if meta.get("status") == "content":
                has_both = (folios_dir / f"{fid}.rst").is_file() and (
                    folios_dir / f"{fid}.notes.rst"
                ).is_file()
                target_status = "verified" if has_both else "pending"
                if reviews[key].get("status") != target_status:
                    reviews[key]["status"] = target_status
                    changed = True
        if changed:
            reviews_path.write_text(
                json.dumps(reviews, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )

    return {
        "edition": EDITION_SLUG,
        "ok": bool(audit.get("ok")) and not diffs,
        "mode": "check" if check else "assembled",
        "audit": audit,
        "units": units_summary,
        "collections": collections,
        "collections_count": len(collections),
        "assembled_files": len(expected_outputs),
        "sources": _count_source_files(res_dir),
        "synced_plates": synced_plates,
        "synced_svgs": synced_svgs,
        "enriched_propositions": enriched_propositions,
        "diffs": diffs,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for ``python -m geometor.byrne.assemble``."""
    parser = argparse.ArgumentParser(description="Assemble and verify GEOMETOR Byrne codex.")
    parser.add_argument("--repo", default=None, help="Repository root path")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify deterministic parity without modifying files",
    )
    parser.add_argument(
        "--notes-only",
        action="store_true",
        help="Update/verify provenance tables in commentary/notes only",
    )
    args = parser.parse_args(argv)
    res = assemble_edition(args.repo, check=args.check, notes_only=args.notes_only)
    print(json.dumps({k: v for k, v in res.items() if k != "units"}, indent=2))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
