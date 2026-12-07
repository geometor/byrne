=========
Changelog
=========

0.3.4 (2026-12-06)
------------------

- **Publication-Grade Title & Structural Parity**: Verified all 8 book containers, 20 Foundations/Definition/Axiom leaves, and all 186 propositions (48 Problems + 138 Theorems) directly against the 1847 William Pickering / Chiswick Press 300-DPI scans, restoring authentic Euclid–Byrne structural headings (``Proposition I.1 — Problem``, ``Proposition I.4 — Theorem``, ``Proposition I.47 — Theorem``, ``Book V, Definition V``, ``Symbols and Abbreviations``), documenting 7 genuine 1847 Chiswick Press running-header pressroom typos in ``notes/`` (``I.22``, ``I.42``, ``II.1``, ``II.5``, ``III.17``, ``IV.16``, ``VI.18``), and moving all scannable modern topics into ``:excerpt:`` collection cards and ``.. rubric::`` headers inside ``summary.rst`` and ``commentary.rst``/``notes.rst``.
- **Provenance Colophon & Hygiene**: Upgraded ``src/geometor/byrne/assemble.py`` to emit compact ``.. container:: provenance-colophon`` blocks via ``render_provenance_colophon`` across all 214 commentary/notes tracks, preserved clean ``docsrc/sources/`` without ``_stats.rst.inc``, and added ``test_primary_source_title_parity_and_provenance_colophon`` in ``tests/test_assemble.py``.
- **Verification**: Passed ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0`` errors/warnings), ``publish folio-links`` (919/919 badges resolved), ``pytest`` (34 passed), ``ruff`` (``0`` issues), title-parity validation (``0`` issues), and ``publish build --clean`` (``0`` warnings).

0.3.3 (2026-12-03)
------------------

- **100% Canonical Source-First Digital Scriptorium Architecture**: Migrated all non-folio codex sources into canonical sibling directories under ``resources/pickering_1847/`` (``en/`` [207], ``summaries/`` [215], ``notes/`` [214 prose-only without duplicated provenance tables], and ``frontmatter/`` [18]), while keeping ``resources/pickering_1847/folios/`` (306 scans, 294 diplomatic ``<NNNN>.rst`` + ``<NNNN>.notes.rst``, 34 full-RGB plates, 34 calibrated SVGs) as the untouched primary witness layer.
- **changed**: Upgraded ``geometor.byrne.assemble`` so ``publish assemble`` deterministically compiles 100% of ``docsrc/coloured_euclid/`` (all 730 files: 8 ``.. collection::`` containers, 206 leaf units with live visual demonstrations compiled from ``folios/``, 8 container sections, 215 summaries, 214 notes/commentaries with freshly generated GitHub PR provenance tables, 18 frontmatter/apparatus files, and all 68 plates/SVGs) purely from ``resources/pickering_1847/`` with unmanaged-file drift detection and full from-scratch idempotence verification in ``tests/test_assemble.py``.

0.3.2 (2026-12-01)
------------------

- **Declarative Collection Container Assembly**: Wired all 8 Book Codex ``.. collection::`` container pages into ``structure_map.json["collections"]`` so ``publish assemble`` deterministically builds every book/chapter container and live ``docsrc/sources/_stats.rst.inc`` coverage stats from source (0 diffs under ``--check``).

0.3.1 (2026-12-01)
------------------

- **changed**: Refine Book Codex collection navigation (removing contrived manual TOCs while preserving authentic historical printed tables of contents), enrich collection cards with curated plain-text ``:excerpt:`` descriptions and representative ``:card_image:`` graphics, and wire Euclid references to canonical ``geometor/euclid`` InterSphinx records via ``publish v0.11.0``.

0.3.0 (2026-11-30)
------------------

- **added**: Complete 306-folio auditable archival layer under ``resources/pickering_1847/``: canonical ``structure_map.json`` (294 visually transcribed content folios + 12 cover, blank, and archive boilerplate leaves), ``resources/folio_reviews.json``, and direct 1-folio-per-turn multimodal scan-vision transcriptions (``<NNNN>.rst`` + ``<NNNN>.notes.rst``) covering all 294 printed pages from Half-Title through Book VI Prop. D and Whittingham's Chiswick Press colophon, logging Pickering 1847 compositorial errata and color-forme quirks.
- **added**: Deterministic ``geometor.byrne.assemble`` pipeline (wired to ``publish assemble``) and ``tests/test_assemble.py`` enriching all 165 previously-stubbed propositions with live four-color ``:byrne-*:`` visual demonstrations (186/186 propositions complete), syncing all 34 un-inverted full-RGB polychrome plates (``invert_png: false``) and 34 paired calibrated ``.euclid-graphic`` SVGs, and injecting auditable GitHub PR ``Folio Audit Trail & Scholarly Provenance`` tables into every ``commentary.rst`` and ``notes.rst``.
- **added**: Complete 3-track ``summary.rst`` coverage across all 207 codex units (book root, 7 Foundations sections, 13 Book II–VI definition/axiom leaves, and all 186 propositions).
- **changed**: Migrated all 528 inline ``.. folio::`` directives across ``docsrc/coloured_euclid/`` to footer-only ``:folios:`` frontmatter rendered exclusively in ``nav.book-footer-folios`` (zero inline folio badges, zero top-bar folio pills), retired legacy OCR dumps (``extracted_text/``) and 33 duplicate root ``.jpg`` scans.

0.2.1 (2026-11-15)
------------------

- **added**: Top-level **Book Collection Gallery** (``.. collection::`` ``:type: book`` ``:sort: order``) in ``docsrc/coloured_euclid/index.rst`` and visible hero ``.. picture::`` plates across all 8 codex sections (``unit-1-foundations``, ``book-i`` through ``book-vi``, and ``unit-7-visual-pseudocode``, all unified onto ``index.rst`` + ``summary.rst`` + ``notes.rst`` companion tracks).
- **added**: ``geometor.byrne.tableaux`` generating 7 theme-adaptive Chiswick Press ``.euclid-graphic`` SVG tableaux (``preliminaries.svg``, ``v_defs.svg``, ``v11.svg``, ``v16.svg``, ``v18.svg``, ``v22.svg``, ``rosetta.svg``) calibrated directly from the 1847 Pickering scan leaves so every Book card and every Book V proposition card renders an inline four-color SVG graphic.

0.2.0 (2026-11-15)
------------------

- **changed**: Split the crammed multi-proposition unit pages (``unit-2-book-i`` through ``unit-6-book-vi``) into **6 dedicated Book sections** (``book-i`` through ``book-vi``, each with ``Overview · Summary · Notes`` tracks and ``.. collection::`` thumbnail galleries) and **21 dedicated per-proposition pages** (``book-i/{01,04,05,15,32,46,47}``, ``book-ii/{04,05,11}``, ``book-iii/{20,31,36}``, ``book-iv/{04,10,11}``, ``book-v/{11,16,18,22}``, ``book-vi/{30}``), each with synchronized ``Proposition · Commentary`` companion tracks.
- **added**: Full 1847 William Pickering / Chiswick Press italicized enunciations, inline ``:byrne-*:`` visual-token demonstrations, and symbolic/chromatic commentary across all 21 showcase propositions, plus hierarchical ``.toc-outline`` Table of Contents styling in ``byrne.css`` and ``docsrc/coloured_euclid/index.rst``.
- **fixed**: Extracted and verified Pickering 1847 Book V folio scans (``0209.jpg``, ``0215.jpg``, ``0219.jpg``, ``0227.jpg``, ``0228.jpg``) directly from ``byrne_1847_pickering.pdf``, correcting the ``V.16`` (*Alternando*) folio link to p. 181 (``0215.jpg``) and documenting the authentic 1847 Chiswick Press ``triangte`` compositorial variant on ``IV.4`` (p. 129, ``0163.jpg``).

0.1.5 (2026-11-15)
------------------

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.4 (2026-11-15)
------------------

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.3 (2026-11-14)
------------------

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.2 (2026-11-14)
------------------

- **changed**: Standardized Book Title Page, top-level Header Navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author/Translator profiles in ``People``, and English structural terminology.

0.1.1 (2026-11-13)
------------------

- Resolve 100% of marginal ``.. folio::`` scan links (18 directives) to Chiswick Press facsimile page scans via ``publish folio-links``.

0.1.0 (2026-11-12)
------------------

- Initialized ``geometor-byrne`` namespace package (``src/geometor/byrne/``), CLI (``geometor-byrne``), and PEP 621 ``pyproject.toml`` targeting Python ``>=3.13``.
- Implemented self-contained Sphinx extension ``geometor.byrne.sphinx_ext`` registering ``:byrne-line:``, ``:byrne-angle:``, ``:byrne-tri:``, ``:byrne-sq:``, ``:byrne-rect:``, ``:byrne-arc:``, ``:byrne-circle:``, ``:byrne-mag:``, and ``:byrne-op:`` with theme-adaptive Chiswick Press CSS variables and bidirectional SVG highlighting (``byrne.css``, ``byrne_interactive.js``).
- Implemented ``geometor.byrne.pseudocode`` modeling Oliver Byrne's 1847 notation as a pointer-free pass-by-value geometric token grammar with 3-way Rosetta comparisons (Heath · Byrne 1847 · GEOMETOR) and static visual-register diagnostics across ``I.1``, ``I.5``, ``I.47``, ``II.11``, ``IV.10``, ``IV.11``, and ``V.16``.
- Constructed and verified 17 exact ``geometor.model.Model`` showcase plates (``I.1``, ``I.4``, ``I.5``, ``I.15``, ``I.32``, ``I.46``, ``I.47``, ``II.4``, ``II.5``, ``II.11``, ``III.20``, ``III.31``, ``III.36``, ``IV.4``, ``IV.10``, ``IV.11``, ``VI.30``) with zero ``sp.Float`` atoms and interactive ``.euclid-graphic`` SVG export.
- Authored synchronized 3-track Book Codex (``docsrc/coloured_euclid/``) with Simson–Heath–G-Index concordance, prosopography, bibliography, and glossary calibrated directly against the 1847 William Pickering / Chiswick Press scan (``firstsixbooksofe00eucl``).
