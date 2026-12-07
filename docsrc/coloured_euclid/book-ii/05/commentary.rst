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

Commentary — Proposition II.5
=============================

.. rubric:: Equal & Unequal Division of a Line — Gnomon Surgery & Completing the Square · Pickering Folio 0092 (p. 58) & Quadratic Area Conservation (II.5 · G.148)

Algebraic Identity Behind ``II.5``
----------------------------------

Setting half-length :math:`a = CB` and offset :math:`x = CD`, the unequal parts are :math:`AD = a + x` and :math:`DB = a - x`, so Proposition II.5 expresses the universal identity:

.. math::

   (a + x)(a - x) + x^2 = a^2.

In :func:`geometor.byrne.constructions.build_ii5`, :math:`A=(0,0), C=(4,0), D=(6,0), B=(8,0)` over :math:`\mathbb{Q}` give :math:`AD \cdot DB = 6 \times 2 = 12` and :math:`CD^2 = 2^2 = 4` (:byrne-sq:`red filled <ii5:< H L G E >>`), summing identically to :math:`CB^2 = 4^2 = 16`. Together with its twin ``II.6`` (external division, used in :ref:`II.11 <byrne-ii-11>` and :ref:`III.36 <byrne-iii-36>`), ``II.5`` forms the geometric engine of Renaissance Cossic quadratic solution (see ``geometor/pacioli``, *Summa* 1494).

1847 Pressroom Note: The Chiswick Press running header on p. 58 (Leaf 92) misprints ``BOOK II. PROP. V. PROB.`` for a deductive Theorem.

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0092``–``0093`` (pp. 58–59) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/byrne/tree/main/resources/pickering_1847/folios>`_ · `Edit this unit <https://github.com/geometor/byrne/tree/main/docsrc/coloured_euclid/book-ii/05>`_.
