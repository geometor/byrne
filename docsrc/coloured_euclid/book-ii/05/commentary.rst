:canonical_id: II.5.commentary
:book: II
:proposition: 5
:order: 5
:type: commentary
:title: Commentary — Proposition II.5
:folio: 0092
:folios: 0092, 0093
:page: 58

.. _byrne-ii-5-commentary:

Commentary on Proposition II.5: Gnomon Surgery & Completing the Square
======================================================================

.. rubric:: Pickering Folio 0092 (p. 58) & Quadratic Area Conservation (II.5 · G.148)

Algebraic Identity Behind ``II.5``
----------------------------------

Setting half-length :math:`a = CB` and offset :math:`x = CD`, the unequal parts are :math:`AD = a + x` and :math:`DB = a - x`, so Proposition II.5 expresses the universal identity:

.. math::

   (a + x)(a - x) + x^2 = a^2.

In :func:`geometor.byrne.constructions.build_ii5`, :math:`A=(0,0), C=(4,0), D=(6,0), B=(8,0)` over :math:`\mathbb{Q}` give :math:`AD \cdot DB = 6 \times 2 = 12` and :math:`CD^2 = 2^2 = 4` (:byrne-sq:`red filled <ii5:< H L G E >>`), summing identically to :math:`CB^2 = 4^2 = 16`. Together with its twin ``II.6`` (external division, used in :ref:`II.11 <byrne-ii-11>` and :ref:`III.36 <byrne-iii-36>`), ``II.5`` forms the geometric engine of Renaissance Cossic quadratic solution (see ``geometor/pacioli``, *Summa* 1494).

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
   * - ``0092``
     - 58
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0092.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0092.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0092.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0092.json>`_
   * - ``0093``
     - 59
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0093.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0093.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0093.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `coloured_euclid/book-ii/05 <https://github.com/geometor/byrne/blob/main/docsrc/coloured_euclid/book-ii/05>`_.
