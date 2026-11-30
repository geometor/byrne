:canonical_id: II.11.commentary
:book: II
:proposition: 11
:order: 11
:type: commentary
:title: Commentary — Proposition II.11
:folio: 0100
:folios: 0100
:page: 66

.. _byrne-ii-11-commentary:

Commentary on Proposition II.11: Exact Q(phi) Area Cancellation & Gateway to the Pentagon
=========================================================================================

.. rubric:: Pickering Folio 0100 (p. 66) & Symbolic Golden Ratio Identity (II.11 · G.154)

Symbolic Verification in :math:`\mathbb{Q}(\phi)`
-------------------------------------------------

In :func:`geometor.byrne.constructions.build_ii11`, setting :math:`|AB| = 1` yields exact coordinates in :math:`\mathbb{Q}(\sqrt{5}) = \mathbb{Q}(\phi)`:

.. math::

   |EB| = \frac{\sqrt{5}}{2}, \qquad
   |AH| = |AF| = \frac{\sqrt{5} - 1}{2} = \phi^{-1}, \qquad
   |HB| = 1 - \phi^{-1} = \frac{3 - \sqrt{5}}{2} = \phi^{-2}.

Both the blue golden square :byrne-sq:`blue filled <ii11:< A F G H >>` and the yellow complement rectangle :byrne-rect:`yellow filled <ii11:< H B D K >>` simplify in SymPy to the exact irrational area :math:`\frac{3 - \sqrt{5}}{2} = 2 - \phi`, with difference identically ``0``. Notice how Byrne styles the divided line :byrne-line:`red solid-dotted <ii11:/ A H /; / H B />` as red solid (:byrne-line:`red solid <ii11:/ A H />`) concatenated with red dotted (:byrne-line:`red dotted <ii11:/ H B />`) so whole and parts remain visually linked yet algebraically distinct!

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
   * - ``0100``
     - 66
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0100.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0100.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0100.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0100.json>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `coloured_euclid/book-ii/11 <https://github.com/geometor/byrne/blob/main/docsrc/coloured_euclid/book-ii/11>`_.
