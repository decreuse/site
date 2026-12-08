.. module:: Stein
   :synopsis: Functional Stein's method

.. rst-class:: hue-stein

=============================================
Stein's method: how good is an approximation?
=============================================

Many random phenomena look alike when they are seen from far enough. The sum
of a lot of small random effects follows the bell curve, a long random walk
looks like Brownian motion, and rare events occur as if they were ruled by the
Poisson law. These results are precious because the limit is much simpler than
the original model. However, they do not say how large the error is when we
replace one by the other.

Stein's method, invented by Charles Stein in the seventies, computes this
error. The idea is to find a random motion for which the limit is an
equilibrium. If this motion hardly disturbs our model, then the model is close
to the limit. Most of my papers on the subject extend this idea from numbers
to richer objects: whole trajectories, clouds of points, records. This is
where :doc:`Malliavin calculus <../Malliavin/mall>` enters the scene, since it
gives the tools to do the calculations.

The papers are listed below, the most recent first. Older ones are on
`HAL <https://hal.archives-ouvertes.fr/search/index/?q=decreusefond&keyword_t=Stein&sort=producedDate_tdate+desc&lang=en>`__.

.. dropdown:: For specialists: which distance, which method?

   The Wasserstein-1 distance between two probability measures on a space :math:`E` is
   defined as

   .. math::
      \sup_{F\in \text{Lip}_1(E)} \left(\int_E F \ d\mu-\int_E F\ d\, \nu\right)

   It was realized relatively recently that Malliavin calculus can be greatly helpful to
   make the necessary computations. For details on the so-called
   Stein-Dirichlet-Malliavin method, please read
   `this paper <https://hal.science/hal-01148692>`__.

2026
====

.. _paper-weak:

Random walks with a memory
--------------------------

.. rst-class:: paper-ref

| **Stein's functional method for weakly dependent random variables**
| L. Coutin, S. D. Kebe, L. Decreusefond. Preprint, September 2026.
| `Read it on HAL <https://hal.science/hal-05755223>`__

Toss a coin many times, take a step to the right for heads and a step to the
left for tails. Seen from far away, your path looks like Brownian motion, the
erratic dance of a grain of pollen in water. This is one of the great theorems
of probability, but it assumes that each step ignores the previous ones. Real
data are not so forgetful. Today's temperature or stock price has something to
do with yesterday's. In this paper, the steps may depend on the past as long
as this memory fades with time. We show that the path still looks like
Brownian motion, and we compute how many steps are needed for the resemblance
to be good. The trick is to cut the path into long blocks separated by gaps,
so that two different blocks have almost forgotten each other. Memory has a
price: the speed we obtain is slower than the one we know for independent
steps.

.. rst-class:: paper-related

Related work:
:ref:`From coin tossing to Brownian motion <lipschitz>`,
:ref:`A random walk which has to come home <paper-bridge>`,
:ref:`One theorem, many models <diffusive>`.

.. _paper-stable-clt:

When the bell curve fails
-------------------------

.. rst-class:: paper-ref

| **New approaches to CLT for stable random variables**
| L. Coutin, L. Decreusefond, L. Huang. Preprint, 2026.
| `Read it on HAL <https://hal.science/hal-05568483>`__

The bell curve appears as soon as we add up a large number of small random
effects. There is a condition, often forgotten: none of these effects can be
huge. Yet huge values do exist. A single earthquake may cost more than all the
other ones of the century, and a few videos gather most of the views on the
Internet. In such situations, the sum does not follow the bell curve any more.
It follows another law, called stable, for which the average or the spread may
not even make sense. The theorem which plays the role of the central limit
theorem in this wilder world is the subject of this paper, for which we
propose new approaches. It is the starting point of a series: one sequel deals
with whole trajectories, another one with the structure of the stable laws
themselves.

.. rst-class:: paper-related

Related work:
:ref:`Paths with large jumps <paper-stable-fclt>`,
:ref:`Taming the wildest random numbers <paper-lepage>`,
:ref:`Crowds of unpredictable size <paper-das>`.

.. _paper-bridge:

A random walk which has to come home
------------------------------------

.. rst-class:: paper-ref

| **Rate of convergence of the conditioned random walk towards the Brownian bridge**
| L. Decreusefond, A. Jacquet. Preprint, January 2026.
| `Read it on HAL <https://hal.science/hal-05460502>`__

Imagine a walker who moves at random but who must be back at the starting
point at a given time. From far away, the path looks like a Brownian bridge,
that is a Brownian motion attached at both ends. This object is more common
than it seems. It tells how far a survey of a thousand people may be from the
whole population, and it is at the heart of a very popular statistical test,
the Kolmogorov-Smirnov test, which decides whether data agree with a model.
Here, we estimate how fast these two examples approach the bridge. The
obligation to come home is the difficulty, since it ties all the steps
together. Our remedy is to observe that, until shortly before the end, the
bridge is an ordinary Brownian motion in which some paths are given more
weight than others. The last moments are treated apart, because there is no
time left to go far.

.. rst-class:: paper-related

Related work:
:ref:`From coin tossing to Brownian motion <lipschitz>`,
:ref:`Random walks with a memory <paper-weak>`.

.. _paper-coupon:

How many packets to complete the sticker album?
-----------------------------------------------

.. rst-class:: paper-ref

| **Convergence rate for the coupon collector's problem with Stein's method**
| B. Costacèque, L. Decreusefond. Stochastic Processes and their Applications, 2026.
| `Read it on HAL <https://hal.science/hal-04865020>`__

Every child who has collected football stickers knows that the last ones take
forever to come. How many stickers should we buy to fill the album? This is
the coupon collector's problem, a classic of probability which also appears in
the testing of software or in biology. When the album is large, the answer
fluctuates according to the Gumbel law, one of the three laws which describe
records such as the highest flood or the hottest day of the century. This is
not a surprise, since we wait for the slowest of all the stickers. But how
accurate is this approximation for a real album, with a few hundred stickers?
To answer, we had to teach Stein's method how to deal with records instead of
sums. This paper is the first step of a program on extreme values.

.. rst-class:: paper-related

Related work:
:ref:`Several records at once <paper-maxvec>`,
:ref:`The hidden dynamics of records <paper-maxfun>`.

2025
====

.. _paper-cox:

How random is a cloud of points?
--------------------------------

.. rst-class:: paper-ref

| **Quantitative Limit Theorems for Cox-Poisson and Cox-Binomial Point Processes**
| H. Adrat, L. Decreusefond. Preprint, October 2025.
| `Read it on HAL <https://hal.science/hal-05294950>`__

Raindrops on a pavement fall anywhere, independently of one another. This is
the Poisson process, the simplest model for points scattered at random, and
the one for which almost everything can be computed. Cars in a city are
different: they all sit on streets, hence they come in clusters. Models in
which the surroundings are random too are known as Cox processes. They are
more realistic but much harder to handle. It is thus tempting to replace them
by a Poisson process, and the question is to know how wrong we are. This paper
gives a guaranteed answer for two large families of such models. The error has
two parts which are clearly separated. One comes from having the wrong number
of points at the wrong place, the other one from the clusters.

.. rst-class:: paper-related

Related work:
:ref:`Functional Poisson approximation <poisson>`,
:ref:`Choosing the right size for a network <paper-uplink>`,
:ref:`Do antennas repel each other? <paper-repulsion>`.

.. _paper-maxvec:

Several records at once
-----------------------

.. rst-class:: paper-ref

| **Stein's method for max-stable random vectors**
| B. Costacèque, L. Decreusefond. Preprint, July 2025.
| `Read it on HAL <https://hal.science/hal-05143694>`__

To build a dike, an engineer needs to know the highest flood we may expect in
a century. To protect a whole valley, this must be known for several towns at
the same time, and the floods are related since the same storm hits everyone.
The laws which describe such joint records are called max-stable. They are the
counterpart of the bell curve when we look at the largest value instead of the
sum. In this paper, we adapt Stein's method to these laws, in any dimension.
As a first application, we measure how much an error on the way the towns are
related changes the prediction. As a second one, we consider a classical
recipe which simulates records by looking at random events one after the
other, from the most severe to the mildest. We tell when it is safe to stop.

.. rst-class:: paper-related

Related work:
:ref:`How many packets to complete the sticker album? <paper-coupon>`,
:ref:`The hidden dynamics of records <paper-maxfun>`,
:ref:`Taming the wildest random numbers <paper-lepage>`.

.. _paper-stable-fclt:

Paths with large jumps
----------------------

.. rst-class:: paper-ref

| **Rate of Convergence in the Functional Central Limit Theorem for Stable Processes**
| L. Coutin, L. Decreusefond, L. Huang. Potential Analysis, 63, 2025.
| `Read it on HAL <https://hal.science/hal-04424279>`__

An albatross looking for food flies around the same place for hours, and then
leaves for a trip of hundreds of kilometres. Stock prices and the traffic on
the Internet do the same: a lot of small moves and, from time to time, a
gigantic jump. Brownian motion cannot reproduce this behaviour since its paths
are continuous. The right model is a stable process. It is known that a random
walk with very uneven steps looks like such a process in the long run. We
prove here how fast this happens, and we do so for the whole trajectory, not
only for the position at the end. The method is simple to state. We first
compare the paths at a finite number of dates, and then we control what may
happen between two dates. Incidentally, this gives a much simpler proof of our
former result on Brownian motion.

.. rst-class:: paper-related

Related work:
:ref:`When the bell curve fails <paper-stable-clt>`,
:ref:`Taming the wildest random numbers <paper-lepage>`,
:ref:`From coin tossing to Brownian motion <lipschitz>`.

2024
====

.. _diffusive:

One theorem, many models
------------------------

.. rst-class:: paper-ref

| **Diffusive limits of Lipschitz functionals of Poisson measures**
| E. Besançon, L. Coutin, L. Decreusefond, P. Moyal. The Annals of Applied Probability, 34, 2024.
| `Read it on HAL <https://hal.science/hal-03283778>`__

Customers in a queue, molecules in a reactor, aftershocks of an earthquake: a
lot of systems evolve by small random jumps. When there are many customers or
many molecules, the jumps become invisible and the system can be described by
a smoother model, which is easier to study. Usually, each system requires its
own proof. This paper shows that a single one is sufficient. All these systems
are built from the same raw material, events which occur at purely random
times, by a machine which transforms them into the evolution we look at. We
prove that the machine is reliable: a small error at the input yields a small
error at the output. It thus remains to know the error on the raw material,
and this had been done before. The result covers Markov chains as well as
Hawkes processes, in which every event makes the next ones more likely.

.. rst-class:: paper-related

Related work:
:ref:`From coin tossing to Brownian motion <lipschitz>`,
:ref:`How far is a queue from its idealized version? <paper-queue>`,
:ref:`Can we undo randomness? <paper-invert>`.

2023
====

.. _paper-das:

Crowds of unpredictable size
----------------------------

.. rst-class:: paper-ref

| **Stein's method for discrete alpha stable point processes**
| L. Decreusefond, A. Vasseur. INFORMS Applied Probability Conference, 2023.
| `Read it on HAL <https://hal.science/hal-04079257>`__

People gather. Some groups have two or three members, others fill a stadium.
When the sizes of the groups vary to this extent, the usual models of points
scattered at random are far from the truth, for they never produce a stadium.
Discrete stable point processes have been invented for this situation. They
are to clouds of points what the stable laws are to numbers. They enjoy a
remarkable property: superpose several independent copies, erase the right
proportion of points at random, and you recover a cloud of the same kind. In
this work, presented as a talk, we use this property to bring these models
within the reach of Stein's method. They have been applied since then to the
deployment of swarms of drones.

.. rst-class:: paper-related

Related work:
:ref:`Swarms of drones <paper-uav>`,
:ref:`When the bell curve fails <paper-stable-clt>`,
:ref:`How random is a cloud of points? <paper-cox>`.

2020
====

.. _paper-queue:

How far is a queue from its idealized version?
----------------------------------------------

.. rst-class:: paper-ref

| **Stein's method for diffusive limits of queueing processes**
| E. Besançon, L. Decreusefond, P. Moyal. Queueing Systems, 95, 2020.
| `Read it on HAL <https://hal.science/hal-01784139>`__

Call centres, web servers and hospitals are all made of queues. To choose the
number of operators or of beds, engineers do not follow every customer. They
replace the queue by a simpler random curve, which is a good approximation
when the system is large. But what does large mean? A hundred customers, a
million? We answer this question for two basic models, the queue with a single
server and the queue in which everybody is served at once. Most of the former
results consider the system once it has settled down. In contrast, we compare
the whole evolution in time, so that the busy hours are covered too. The
techniques of this paper have then been extended to a much wider class of
systems.

.. rst-class:: paper-related

Related work:
:ref:`One theorem, many models <diffusive>`,
:ref:`From coin tossing to Brownian motion <lipschitz>`,
:ref:`Choosing the right size for a network <paper-uplink>`.

.. _lipschitz:

From coin tossing to Brownian motion
------------------------------------

.. rst-class:: paper-ref

| **Donsker's theorem in Wasserstein-1 distance**
| L. Coutin, L. Decreusefond. Electronic Communications in Probability, 25, 2020.
| `Read it on HAL <https://hal.science/hal-02098892>`__

In 1951, Monroe Donsker proved that a random walk, seen from far away, looks
like Brownian motion. This theorem is used every day, in finance, in physics
or in statistics, to replace a complicated model by a universal one. It says
that the two paths are close after a large number of steps, but not how close.
We had already obtained an answer, for a restricted way of measuring the gap
between two random paths. In this paper, we reach at last the most natural
one, known as the Wasserstein distance. Roughly speaking, it is the cost of
transforming a family of paths into the other one. This short paper is the
cornerstone of most of our later work on trajectories.

.. rst-class:: paper-related

Related work:
:ref:`Random walks with a memory <paper-weak>`,
:ref:`A random walk which has to come home <paper-bridge>`,
:ref:`One theorem, many models <diffusive>`,
:ref:`Not only where you are but also how you came <paper-rough>`.

.. dropdown:: For specialists: the precise statement, slides and BibTeX

   In previous papers (`hal-01551694 <https://hal.science/hal-01551694>`__ and
   `hal-00717812 <https://hal.science/hal-00717812>`__), we analyzed the rate of
   convergence of a random walk

   .. math::

      X^m(t)=\frac{1}{\sqrt{m}}\left( \sum_{j=1}^{[mt]} X_j+(mt-[mt])X_{[mt+1]}\right)

   to a Brownian motion in different functional spaces. We here at last prove that

   .. math::

      \sup_{F\in \text{Lip}_1(W_{\alpha,p})} \left(\mathbf E[F(X^m)]-\mathbf E[F(B)]\right)\le c m^{-1/6+\alpha/3}\log m

   where

   .. math::

      W_{\alpha,p}=\{f\, :\, [0,1]\to \mathbf R,\ \int_0^1\int_0^1 \frac{|f(t)-f(s)|^p}{|t-s|^{1+\alpha p}}\ ds\ dt<\infty\}

   :download:`Slides of a presentation <../../_files/lipschitz_slides.pdf>`

   .. code-block:: bibtex

      @Article{Coutin2020,
        author       = {Coutin, L. and Decreusefond, L.},
        date         = {2020},
        journaltitle = {Electronic Communications in Probability},
        title        = {Donsker's theorem in {W}asserstein-1 distance},
        doi          = {10.1214/20-ecp308},
        pages        = {Paper No. 27, 13},
        volume       = {25},
        mrnumber     = {4089734}}

.. _paper-rough:

Not only where you are but also how you came
--------------------------------------------

.. rst-class:: paper-ref

| **Stein's method for rough paths**
| L. Coutin, L. Decreusefond. Potential Analysis, 2020.
| `Read it on HAL <https://hal.science/hal-01551694>`__

A boat on a sea full of currents, pushed by a wind which changes all the time,
does not end at the same place if the gusts arrive in a different order. To
predict its position, it is not sufficient to record the wind. We must also
record the areas enclosed by its curve. This is the starting point of the
theory of rough paths, which has changed the way we think of systems driven by
noise. Imagine now that the wind is a random walk, and that we keep track of
these areas as well. Does it still look like Brownian motion with its own
areas? It does, and we estimate how fast the two become similar. Hence, we may
control the error when a computer replaces a continuous noise by a sequence of
random steps.

.. rst-class:: paper-related

Related work:
:ref:`From coin tossing to Brownian motion <lipschitz>`,
:ref:`One theorem, many models <diffusive>`.

Before 2020
===========

.. _poisson:

Functional Poisson approximation
--------------------------------

**Abstract:** A Poisson or a binomial process on an abstract state space and a symmetric function f acting on k-tuples of its points are considered. They induce a point process on the target space of f. The main result is a functional limit theorem which provides an upper bound for an optimal transportation distance between the image process and a Poisson process on the target space. The technical background are a version of Stein's method for Poisson process approximation, a Glauber dynamics representation for the Poisson process and the Malliavin formalism. As applications of the main result, error bounds for approximations of U-statistics by Poisson, compound Poisson and stable random variables are derived and examples from stochastic geometry are investigated.

`Read it on HAL <https://hal.science/hal-01010967>`__

.. dropdown:: BibTeX

   .. code-block:: bibtex

      @article{decreusefond:hal-01010967,
      TITLE = {{Functional Poisson approximation in Kantorovich-Rubinstein distance with applications to U-statistics and stochastic geometry}},
      AUTHOR = {Decreusefond, Laurent and Schulte, Matthias and Th{\"a}le, Christoph},
      URL = {https://hal.archives-ouvertes.fr/hal-01010967},
      JOURNAL = {{Annals of Probability}},
      VOLUME = {44},
      NUMBER = {3},
      PAGES = {2147-2197},
      YEAR = {2016},
      KEYWORDS = {Poisson process ; Stein method ; stochastic geometry ; Malliavin calculus},
      PDF = {https://hal.archives-ouvertes.fr/hal-01010967/file/PPPConv13.pdf},
      HAL_ID = {hal-01010967},
      }
