.. module:: Homology
   :synopsis: Point processes, topological algebra and applications to wireless systems

.. rst-class:: hue-topo

===============================
Random points, shapes and holes
===============================

Trees in a forest, antennas in a city, galaxies in the sky: a map is often a
cloud of points. Some points attract each other, some keep their distance,
others do not care. How can we tell the difference, and how can we simulate
such clouds on a computer? This is the first subject of this page.

The second one is the shape of the cloud. Draw a disc around each antenna. Is
the city covered, or is there a hole without signal? Algebraic topology is the
branch of mathematics which counts holes. When the points are random, it meets
probability, and a lot of new questions arise. Some of them come from
:doc:`wireless networks <../Networks/networks>`.

The papers are listed below, the most recent first. Older ones are on
`HAL <https://hal.archives-ouvertes.fr/search/index/?q=decreusefond&submit=&keyword_t=Homology&sort=producedDate_tdate+desc>`__.

2025
====

.. _paper-bergman:

Points which flee to the border
-------------------------------

.. rst-class:: paper-ref

| **Optimal transport, determinantal point processes and the Bergman kernel**
| W. Driot, L. Decreusefond. Preprint, July 2025, new version in March 2026.
| `Read it on arXiv <https://arxiv.org/abs/2507.08204>`__

Some points do not like one another. Particles with the same electric charge
or trees which compete for light keep their distance. Mathematicians have a
family of models for this behaviour, and some of them are related to amazingly
different questions. The one we look at here describes the zeros of a random
series, and all its points live in a disc. They repel each other so strongly
that they crowd near the border, and there are infinitely many of them. So,
how can we draw a picture on a computer? We need to forget some of them. We
show how many points must be kept for the picture to be faithful, and we bound
the error. We also explain why some natural ideas, like drawing the border
only, are bound to fail.

.. rst-class:: paper-related

Related work:
:ref:`Drawing points which repel each other <simulationGinibre>`,
:ref:`Do antennas repel each other? <paper-repulsion>`.

2024
====

.. _paper-simplicial:

A loop which looks for holes
----------------------------

.. rst-class:: paper-ref

| **Random walks on simplicial complexes**
| T. Bonis, L. Decreusefond, V. C. Tran, Z. I. Zhang. Preprint, 2024.
| `Read it on HAL <https://hal.science/hal-04544608>`__

A walker who wanders at random in a network ends up knowing it well. This is
the idea behind the first version of Google, which ranked the pages of the web
by the number of visits of such a walker. But a walker who jumps from a point
to another one does not see holes. Yet holes matter. They are the areas
without signal in a mobile network, or the cavities of a molecule. In this
work, the walker is replaced by a loop, like a rubber band lying on a surface
made of triangles. At each step, the loop slips over a triangle. If there is
no hole, then it may shrink to a point. Otherwise, it remains stuck around the
hole, and betrays it. We study how this loop moves, what it becomes when the
triangles are tiny, and how to use it to detect holes.

.. rst-class:: paper-related

Related work:
:ref:`Random networks made of groups <paper-hypergraph>`,
:ref:`When a hidden cause links everything <paper-conditional>`,
:ref:`The shadow of buildings <paper-blockage>`.

.. _paper-repulsion:

Do antennas repel each other?
-----------------------------

.. rst-class:: paper-ref

| **Point Process Discrimination According to Repulsion**
| H. Adrat, L. Decreusefond. Computo, 2024.
| `Read it on HAL <https://hal.science/hal-04478587>`__

Look at a map of the mobile phone antennas in Paris. Have they been placed at
random, or does each one keep away from the others? The eye cannot tell, and
there is only one map, hence no way to compute an average. We propose a test
based on geometry. Give to each antenna the area which is closer to it than to
any other one. If the antennas repel each other, then these areas are rounder.
It is thus sufficient to measure how round they are. Trained on simulated
maps, our test finds the right answer in about 85% of the cases, with only the
five areas in the centre of the map. For the true antennas, the verdict is
most often that they do repel each other. The article is published in a
journal dedicated to reproducible research, so that the computations can be
inspected.

.. rst-class:: paper-related

Related work:
:ref:`Drawing points which repel each other <simulationGinibre>`,
:ref:`How random is a cloud of points? <paper-cox>`,
:ref:`A reversible lane for data <paper-tdd>`.

2021
====

.. _simulationGinibre:

Drawing points which repel each other
-------------------------------------

.. rst-class:: paper-ref

| **Optimal transport between determinantal point processes and application to fast simulation**
| L. Decreusefond, G. Moroz. Modern Stochastics: Theory and Applications, 8, 2021.
| `Read it on HAL <https://hal.science/hal-02984323>`__ | `get the code <https://gitlab.inria.fr/gmoro/point_process>`__

Points scattered independently of one another leave large gaps and form
clusters. Points which repel each other cover the space in a much more even
way. This makes them attractive to model particles or antennas, and to pick a
varied sample from a large set of data. Unfortunately, the usual algorithm
which generates them is slow. A lot of points are proposed and then rejected,
and each trial is costly. For models which look the same in all directions, we
show how to avoid both problems at the price of a small error. Optimal
transport, the art of moving a pile of sand at the lowest cost, tells us that
this error becomes negligible. The program is freely available.

.. rst-class:: paper-related

Related work:
:ref:`Points which flee to the border <paper-bergman>`,
:ref:`Do antennas repel each other? <paper-repulsion>`.

.. dropdown:: For specialists: the abstract and BibTeX

   The simulation of determinantal point processes by the classical algorithm
   introduced by `Hough et al. <https://projecteuclid.org/journals/probability-surveys/volume-3/issue-none/Determinantal-Processes-and-Independence/10.1214/154957806000000078.full>`__
   suffers from two flaws: a large number of rejections and a huge number of
   computations to obtain the densities. For radially symmetric determinantal point
   processes, like the :math:`\beta`-Ginibre or Bergman processes, we show how to
   overcome these two difficulties and obtain a fast approximate simulation. The
   errors are evaluated in Wasserstein distances and shown to be asymptotically
   evanescent.

   .. code-block:: bibtex

      @article{decreusefond_moroz_2021,
        author  = {Laurent Decreusefond and Guillaume Moroz},
        title   = {Optimal transport between determinantal point processes and application to fast simulation},
        journal = {Modern Stochastics: Theory and Applications},
        volume  = {8},
        number  = {2},
        year    = {2021},
        pages   = {209--237},
        doi     = {10.15559/21-VMSTA180},
        issn    = {2351-6046}}

2020
====

.. _paper-hypergraph:

Random networks made of groups
------------------------------

.. rst-class:: paper-ref

| **Construction and Random Generation of Hypergraphs with Prescribed Degree and Dimension Sequences**
| N. A. Arafat, D. Basu, L. Decreusefond, S. Bressan. DEXA, 2020.
| `Read it on HAL <https://hal.science/hal-02541206>`__

A social network is usually drawn as dots joined by lines. But a research
paper may have five authors, and a group chat may have thirty members. A line
between two dots is not enough to describe them, and we need networks made of
groups, called hypergraphs. To know whether a real network is special, we must
compare it with a random one of the same kind: everybody belongs to as many
groups as in reality, and the groups have the same sizes. It is not so easy to
generate. We give an algorithm which does it and which is proved to be
correct. It may create any network of this kind. In our experiments, it gives
estimates of the properties of networks which are stable and accurate.

.. rst-class:: paper-related

Related work:
:ref:`A loop which looks for holes <paper-simplicial>`,
:ref:`When a hidden cause links everything <paper-conditional>`.
