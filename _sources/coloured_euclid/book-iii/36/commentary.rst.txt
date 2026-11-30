:canonical_id: III.36.commentary
:book: III
:proposition: 36
:order: 36
:type: commentary
:title: Commentary — Proposition III.36
:folio: 0155
:folios: 0155
:page: 121

.. _byrne-iii-36-commentary:

Commentary on Proposition III.36: Three-Part Secant Encoding & Tangent Power Invariant
======================================================================================

.. rubric:: Pickering Folio 0155 (p. 121) & Exact Rational Secant-Tangent Power (III.36 · G.201)

Tripartite Line Token on Pickering p. 121
-----------------------------------------

Pickering **p. 121 (Leaf 155)** showcases one of Byrne's cleverest compound line tokens: the diameter-secant :math:`AD` is printed inline as a single horizontal bar made of **black solid** (:math:`AO`) + **red dotted** (:math:`OC`) + **red solid** (:math:`CD`). This single compound token lets the reader see simultaneously:

1. The bisected diameter (:math:`AO = OC`, invoking ``II.6``),
2. The right-triangle hypotenuse :math:`OD = OC + CD` (invoking :ref:`I.47 <byrne-i-47>`), and
3. The whole cutting line :math:`AD = AO + OC + CD` multiplied (:byrne-op:`rect-by`) by external part :math:`CD`.

Exact Symbolic Verification over :math:`\mathbb{Q}`
---------------------------------------------------

In :func:`geometor.byrne.constructions.build_iii36`, circle radius :math:`r = 3`, external point :math:`D` at distance :math:`|OD| = 5`, external segment :math:`|DC| = 2`, whole secant :math:`|DA| = 8`, and rational contact point :math:`T = (\frac{9}{5}, \frac{12}{5})` satisfy :math:`|DT|^2 = Q(D, T) = 16 = 8 \times 2 = |DA| \cdot |DC|` identically over :math:`\mathbb{Q}`.

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Every paragraph and figure in this section is compiled directly from visually vetted per-folio transcriptions. Scholars can inspect the original 300-DPI scan, diplomatic transcription, and philological decision log for each folio below, or propose refinements directly via a GitHub Pull Request:

.. list-table:: Primary-Source Folio Traceability
   :header-rows: 1
   :widths: 14 14 14 58

   * - Folio
     - Printed Page
     - Signature
     - Source Witness & Decision Log (GitHub)
   * - ``0155``
     - 121
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0155.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0155.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0155.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0155.json>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `coloured_euclid/book-iii/36 <https://github.com/geometor/byrne/blob/main/docsrc/coloured_euclid/book-iii/36>`_.
