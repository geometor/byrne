:type: log
:date: 2026-11-30
:title: Complete 306-Folio Auditable Pipeline, Visual Proofs & Polychrome Preservation (v0.3.0)

Complete 306-Folio Auditable Pipeline & Visual Proofs (v0.3.0)
==============================================================

.. rubric:: Direct Scan-Vision Transcription of All 294 Pickering 1847 Leaves, Deterministic Assembly & Footer-Only Folio Provenance

Summary of Changes
------------------

1. **Canonical 306-Folio Archival Layer (``resources/pickering_1847/``)**:
   Upgraded ``structure_map.json`` to the canonical per-folio mapping covering all 306 scans (294 content folios + 12 visually verified cover, flyleaf, blank-verso, and Internet Archive boilerplate leaves), retired legacy ``extracted_text/`` OCR dumps and 33 duplicate root ``.jpg`` scans, and seeded ``resources/folio_reviews.json`` alongside 34 polychrome plate manifests pinned to ``invert_png: false``.
2. **Direct Multimodal Scan-Vision Transcription (294/294 Content Folios)**:
   Inspected every single 1847 Pickering / Chiswick Press leaf directly via vision (1 scan per turn) to author ``<NNNN>.rst`` and ``<NNNN>.notes.rst`` across Preliminaries (pp. i–xxix) and Books I–VI (pp. 1–268), encoding over 8,400 inline ``:byrne-*:`` visual tokens and documenting compositorial errata and ink-pass anomalies throughout the 1847 printing.
3. **Deterministic Assembly & Complete 3-Track Codex (``geometor.byrne.assemble``)**:
   Wired ``publish assemble`` to enrich all 165 non-showcase proposition pages with live ``.. container:: byrne-eq-block`` demonstrations (all 186/186 propositions complete), preserve the 21 hand-wired interactive showcase plates and all 34 un-inverted full-RGB polychrome plates, author all 207 missing ``summary.rst`` tracks, migrate all inline ``.. folio::`` directives to footer-only ``:folios:`` frontmatter, and inject GitHub PR ``Folio Audit Trail & Scholarly Provenance`` tables into every ``commentary.rst`` and ``notes.rst``.
