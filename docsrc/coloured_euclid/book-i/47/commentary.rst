:canonical_id: I.47.commentary
:book: I
:proposition: 47
:order: 47
:type: commentary
:title: Commentary — Proposition I.47
:folio: 0082
:folios: 0082, 0083
:page: 48

.. _byrne-i-47-commentary:

Commentary on Proposition I.47: Euclid's Windmill, Boundary Stroke Modulation & Rational Coordinates
====================================================================================================

.. rubric:: Pickering Folios 0082–0083 (pp. 48–49) & Exact Q Invariants (I.47 · G.140)

Boundary Stroke Modulation Under Register Pressure
--------------------------------------------------

In ``I.47`` (Pickering **pp. 48–49, Leaves 82–83**), the solid red square :byrne-sq:`red filled <i47:< A C K H >>` and solid blue rectangle :byrne-rect:`blue filled <i47:< C L M E >>` must also have their outer edges cited as 1D segments in the SAS congruence step (:just:`I.4`). Because a red solid line would vanish into a red solid square, Byrne prints the outer edge of the red square as :byrne-line:`blue dotted <i47:/ C K />` and the right edge of the blue rectangle as :byrne-line:`red dashed <i47:/ C E />`—a textbook resolution of :term:`chromatic register pressure <register-pressure>`, reducing Heath's **314 words** and **64 vertex pointers** to **25 words** and **zero pointers**.

Exact Rational Trigonometry Model in ``geometor.byrne``
-------------------------------------------------------

In :func:`geometor.byrne.constructions.build_i47`, ``I.47`` is modeled over pure rational coordinates :math:`\mathbb{Q}` (:math:`B = (0, 0)`, :math:`C = (5, 0)`, :math:`A = (\frac{9}{5}, \frac{12}{5})`), yielding exact integer leg and hypotenuse quadrances:

.. math::

   Q(A, B) = 9, \qquad Q(A, C) = 16, \qquad Q(B, C) = 25 = 9 + 16,

perpendicular spread :math:`s(AB, AC) = 1`, altitude foot :math:`L = (\frac{9}{5}, 0)` partitioning the hypotenuse square into area :math:`5 \times \frac{9}{5} = 9` (:byrne-rect:`yellow filled <i47:< B L M D >>`) and area :math:`5 \times \frac{16}{5} = 16` (:byrne-rect:`blue filled <i47:< C L M E >>`), and equal windmill-chord quadrances :math:`Q(A, D) = Q(F, C) = 58`.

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
   * - ``0082``
     - 48
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0082.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0082.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0082.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0082.json>`_
   * - ``0083``
     - 49
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0083.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0083.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0083.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `coloured_euclid/book-i/47 <https://github.com/geometor/byrne/blob/main/docsrc/coloured_euclid/book-i/47>`_.
