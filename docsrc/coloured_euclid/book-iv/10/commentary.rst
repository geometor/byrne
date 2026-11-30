:canonical_id: IV.10.commentary
:book: IV
:proposition: 10
:order: 10
:type: commentary
:title: Commentary — Proposition IV.10
:folio: 0169
:folios: 0169, 0170
:page: 135

.. _byrne-iv-10-commentary:

Commentary on Proposition IV.10: Golden Ratio Meets Tangent-Chord Geometry in Q(phi, sqrt(10 - 2*sqrt(5)))
==========================================================================================================

.. rubric:: Pickering Folios 0169–0170 (pp. 135–136) & Cyclotomic Field Verification (IV.10 · G.223)

Architectural Keystone of Books I–IV
------------------------------------

Pickering **pp. 135–136 (Leaves 169–170)** unite four books of the *Elements* in a single two-circle plate (:byrne-circle:`red <iv10:( A B )>` and :byrne-circle:`blue <iv10:( P A )>`):

1. Golden area division (:ref:`II.11 <byrne-ii-11>`) supplies :math:`|AB| \cdot |CB| = |AC|^2`;
2. Setting :math:`|BD| = |AC|` converts that area equality into tangent-secant power :math:`|AB| \cdot |CB| = |BD|^2`, proving :math:`BD` tangent to circumcircle :math:`(ACD)` (``III.37``);
3. Tangent-chord equality (``III.32``) transfers the :math:`36^\circ` apex angle into :math:`\triangle BCD`, revealing three equal :math:`\phi^{-1}` segments (:math:`AC = CD = BD`) and base angles :math:`72^\circ = 2 \times 36^\circ`.

Exact Symbolic Field in ``geometor.byrne``
------------------------------------------

In :func:`geometor.byrne.constructions.build_iv10`, unit legs :math:`|AB| = |AD| = 1` and base :math:`|BD| = \phi^{-1} = \frac{\sqrt{5}-1}{2}` lie in :math:`\mathbb{Q}(\phi, \sqrt{10 - 2\sqrt{5}})`, with apex spread :math:`s_{36^\circ} = \frac{5 - \sqrt{5}}{8}` and base spread :math:`s_{72^\circ} = \frac{5 + \sqrt{5}}{8} = 4 s_{36^\circ}(1 - s_{36^\circ})`.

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
   * - ``0169``
     - 135
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0169.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0169.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0169.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0169.json>`_
   * - ``0170``
     - 136
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0170.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0170.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0170.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `coloured_euclid/book-iv/10 <https://github.com/geometor/byrne/blob/main/docsrc/coloured_euclid/book-iv/10>`_.
