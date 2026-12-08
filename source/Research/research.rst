.. _Research:

========
Research
========

I study randomness, and in particular what can be said with certainty about
it. The summaries on these pages are written for readers who are not
specialists. I hope that they will make you want to open the papers.

.. grid:: 1 1 2 2
   :gutter: 3
   :class-container: home-cards

   .. grid-item-card:: Stein's method
      :link: Stein/stein
      :link-type: doc

      We like to replace a complicated model by a simple one. How large is the error?

   .. grid-item-card:: Malliavin calculus
      :link: Malliavin/mall
      :link-type: doc

      What changes in a random result when we modify one of its ingredients?

   .. grid-item-card:: Random points, shapes and holes
      :link: Topology/topo
      :link-type: doc

      Points which repel each other, networks made of groups, loops which look for holes.

   .. grid-item-card:: Wireless networks
      :link: Networks/networks
      :link-type: doc

      How many antennas, drones or satellites do we need when nothing is certain?

How the papers fit together
===========================

From random walks to Brownian motion
------------------------------------

In 2020, we measured
:ref:`how fast a random walk starts to look like Brownian motion <lipschitz>`.
Since then, we have made the walk more and more realistic. We may
:ref:`record the areas it draws <paper-rough>`,
:ref:`give it a memory <paper-weak>` or
:ref:`force it to come home <paper-bridge>`. In parallel, similar ideas were
applied to :ref:`queues <paper-queue>`, and then to
:ref:`a much larger class of systems <diffusive>`.

When one event outweighs all the others
---------------------------------------

The bell curve is of no use for phenomena with huge values. We need
:ref:`another limit <paper-stable-clt>`, and we have to consider it for
:ref:`trajectories with large jumps <paper-stable-fclt>` and for
:ref:`clouds of points <paper-das>`, with an application to
:ref:`swarms of drones <paper-uav>`. The latest paper explains
:ref:`how these wild random numbers are built from random points <paper-lepage>`,
and what we gain from it.

Records and extremes
--------------------

Replace the sum of random numbers by the largest one: this is the world of
floods and heat waves. It begins with :ref:`a children's game <paper-coupon>`,
goes on with :ref:`several records at once <paper-maxvec>` and relies on
:ref:`a general theory of records <paper-maxfun>`. The starting point of this
theory, to build everything from random points, is the same as
:ref:`for sums with huge values <paper-lepage>`.

Clouds of points
----------------

Some points repel each other. We learn
:ref:`to draw them quickly <simulationGinibre>`,
:ref:`even when there are infinitely many of them <paper-bergman>`, and
:ref:`to recognize them on a real map <paper-repulsion>`. Other ones form
clusters, and we measure
:ref:`how far they are from the simplest model <paper-cox>`.

Groups, loops and hidden causes
-------------------------------

A network is more than dots and lines. It may be
:ref:`made of groups <paper-hypergraph>`, it may
:ref:`have holes <paper-simplicial>`, and it may be ruled by
:ref:`a cause that we do not see <paper-conditional>`.

Events which trigger other events
---------------------------------

Earthquakes and viral messages have something in common: each event makes the
next ones more likely. We propose
:ref:`a new way to build the corresponding models <paper-invert>`, and we
study :ref:`their behaviour in the long run <diffusive>`.

From theory to antennas
-----------------------

The way to engineering is short. A phone
:ref:`in the shadow of a building <paper-blockage>`,
:ref:`a smart mirror on a wall <paper-ris>`, an operator who has to
:ref:`choose the size of a network <paper-uplink>` or
:ref:`of a satellite <paper-satellite>`, antennas which
:ref:`share a channel <paper-tdd>`: all of them are described by random points
or random landscapes.

All the papers since 2020
=========================

The most recent first. Each title leads to a short summary and to the paper.

2026
----

- :ref:`Additive LePage representation and consequences <paper-lepage>`
- :ref:`Malliavin structure for conditionally independent random variables <paper-conditional>`
- :ref:`Stein's functional method for weakly dependent random variables <paper-weak>`
- :ref:`Statistically Robust Resource Block Allocation for Satellite Communications <paper-satellite>`
- :ref:`New approaches to CLT for stable random variables <paper-stable-clt>`
- :ref:`Rate of convergence of the conditioned random walk towards the Brownian bridge <paper-bridge>`
- :ref:`Convergence rate for the coupon collector's problem with Stein's method <paper-coupon>`

2025
----

- :ref:`Quantitative Limit Theorems for Cox-Poisson and Cox-Binomial Point Processes <paper-cox>`
- :ref:`Functional analysis of multivariate max-stable distributions <paper-maxfun>`
- :ref:`Optimal transport, determinantal point processes and the Bergman kernel <paper-bergman>`
- :ref:`Stein's method for max-stable random vectors <paper-maxvec>`
- :ref:`Invertibility of functionals of the Poisson process and applications <paper-invert>`
- :ref:`Rate of Convergence in the Functional Central Limit Theorem for Stable Processes <paper-stable-fclt>`

2024
----

- :ref:`Performance analysis of a RIS-assisted communications <paper-ris>`
- :ref:`Modeling UAV Swarm Deployment Based on Sibuya Process <paper-uav>`
- :ref:`Random walks on simplicial complexes <paper-simplicial>`
- :ref:`Point Process Discrimination According to Repulsion <paper-repulsion>`
- :ref:`Diffusive limits of Lipschitz functionals of Poisson measures <diffusive>`

2023
----

- :ref:`Stein's method for discrete alpha stable point processes <paper-das>`

2022
----

- :ref:`Selected Topics in Malliavin Calculus. Chaos, Divergence and So Much More <book-malliavin>`
- :ref:`A User Centric Blockage Model for Wireless Networks <paper-blockage>`

2021
----

- :ref:`Optimal transport between determinantal point processes and application to fast simulation <simulationGinibre>`
- :ref:`Uplink Dimensioning Over Log-Normal Shadowing for OMA and NOMA Schemes <paper-uplink>`

2020
----

- :ref:`Construction and Random Generation of Hypergraphs with Prescribed Degree and Dimension Sequences <paper-hypergraph>`
- :ref:`Stein's method for diffusive limits of queueing processes <paper-queue>`
- :ref:`Dynamic-TDD Interference Tractability Approaches and Performance Analysis in Macro-Cell and Small-Cell Deployments <paper-tdd>`
- :ref:`Donsker's theorem in Wasserstein-1 distance <lipschitz>`
- :ref:`Stein's method for rough paths <paper-rough>`

.. toctree::
   :hidden:
   :maxdepth: 1

   Stein/stein
   Malliavin/mall
   Topology/topo
   Networks/networks
