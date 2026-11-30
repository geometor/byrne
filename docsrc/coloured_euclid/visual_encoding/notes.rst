:folio: 0014
:folios: 0014
:page: x
:type: notes
:title: Visual Encoding Notes

.. _byrne-visual-encoding-notes:
.. _byrne-unit-7-notes:

Visual Encoding Notes: Compiler Diagnostics & Interactive Synthesis
===================================================================

.. rubric:: Static Register Checking & Future Extensions

Automated Register Auditing (:func:`~geometor.byrne.pseudocode.analyze_visual_registers`)
-----------------------------------------------------------------------------------------

When our static analyzer audits all seven propositions in :data:`~geometor.byrne.pseudocode.ROSETTA_PROGRAMS`, it verifies ``is_unambiguous == True`` across every proposition while automatically classifying Byrne's two register-extension mechanisms:

* **Symmetric Congruence Twins** (`I.5`, `I.47`, `IV.11`): Multiple `geom_ref` paths deliberately share a visual token because their equality is an invariant of the configuration.
* **Stroke Modulation** (`I.47`, `II.11`, `IV.10`, `IV.11`): Dashed, dotted, and solid-dotted strokes expand 4 colors into 16 distinct 1D line registers without requiring additional printing inks.

Interactive Synergy in the Browser
----------------------------------

In print (1847), a reader still locates a :byrne-rect:`yellow filled` token on the diagram by color perception alone. In ``geometor/byrne``, ``byrne_interactive.js`` and ``geometor_interactive.js`` unite Byrne's pass-by-value color tokens with GEOMETOR's exact ``data-ref`` graph—so hovering or locking any inline glyph dims unrelated ink and pulses the exact SymPy-constructed geometric entity!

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
   * - ``0014``
     - x
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/byrne/main/resources/pickering_1847/folios/0014.png>`_ · `Transcription (.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0014.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/byrne/blob/main/resources/pickering_1847/folios/0014.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `coloured_euclid/visual_encoding <https://github.com/geometor/byrne/blob/main/docsrc/coloured_euclid/visual_encoding>`_.
