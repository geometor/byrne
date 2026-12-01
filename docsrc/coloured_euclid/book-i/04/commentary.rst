:canonical_id: I.4.commentary
:book: I
:proposition: 4
:order: 4
:type: commentary
:title: Commentary — Proposition I.4
:folio: 0038
:folios: 0038
:page: 4

.. _byrne-i-4-commentary:

Commentary on Proposition I.4: Congruence-Twin Coloring & Superposition (*Epharmozein*)
=======================================================================================

.. rubric:: Chromatic Equivalence Classes & Rational Coordinates (I.4 · G.90)

Intentional Congruence-Twin Registers
-------------------------------------

Proposition I.4 (Pickering **p. 4, Leaf 38**) introduces Byrne's signature device for congruence theorems: **intentional register sharing** (:term:`congruence-twin <congruence-twin>`). Rather than assigning six distinct colors to the six sides of two triangles, Byrne colors corresponding parts with the *same* ink—making equality of hypothesis and conclusion visually isomorphic:

* Equal left legs share :byrne-line:`red solid <i4:/ A B /; / D E />`, equal right legs share :byrne-line:`blue solid <i4:/ A C /; / D F />`, and equal bases share :byrne-line:`black solid <i4:/ B C /; / E F />`.
* Opposite each colored side, Byrne assigns a complementary angle color (:byrne-angle:`red <i4:< A C B ); < D F E )>` opposite red leg, :byrne-angle:`blue <i4:< C B A ); < F E D )>` opposite blue leg, :byrne-angle:`yellow <i4:< B A C ); < E D F )>` opposite black base) so "angles subtended by equal sides" becomes an immediate chromatic pairing.

Symbolic Verification over :math:`\mathbb{Q}`
---------------------------------------------

In :func:`geometor.byrne.constructions.build_i4`, both triangles are modeled over :math:`\mathbb{Q}` via exact rational translation, confirming identical side quadrances :math:`Q(A,B)=Q(D,E)`, :math:`Q(A,C)=Q(D,F)`, :math:`Q(B,C)=Q(E,F)` and identical vertex spreads. Compare ``geometor/hilbert`` (*Axiom III.5*), where Hilbert elevates ``I.4`` from a superposition argument (*epharmozein*, :just:`[C.N.4] <euclid:I.cn.4>`) to an explicit congruence axiom.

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
   * - ``0038``
     - 4
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0038.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0038.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0038.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0038.json>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `coloured_euclid/book-i/04 <https://github.com/geometor/byrne/blob/main/docsrc/coloured_euclid/book-i/04>`_.
