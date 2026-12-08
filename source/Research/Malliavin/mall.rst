.. module:: Malliavin
   :synopsis: Malliavin calculus references

.. rst-class:: hue-mall

==============================================
Malliavin calculus: differentiating randomness
==============================================

What happens to the result of a random experiment if we slightly change one of
its ingredients? We may move a step of a random walk, add a point to a cloud
of points, or shift the date of an earthquake. Malliavin calculus gives a
precise meaning to this question. It does for randomness what derivatives do
for ordinary functions.

It was first invented for Brownian motion. A good part of my work is to carry
it over to other kinds of randomness: random points, independent or almost
independent quantities, numbers with huge values, records. Each time, the
reward is the same. We learn how much a complicated random quantity
fluctuates, and we get the tools which are needed for :doc:`Stein's method
<../Stein/stein>`.

The papers are listed below, the most recent first. Older ones are on
`HAL <https://hal.archives-ouvertes.fr/search/index/?qa[keyword_t][]=Malliavin+calculus&qa[text][]=Decreusefond&qa[text][]=&sort=producedDate_tdate+desc>`__.

2026
====

.. _paper-lepage:

Taming the wildest random numbers
---------------------------------

.. rst-class:: paper-ref

| **Additive LePage representation and consequences**
| H. Adrat, L. Coutin, L. Decreusefond, L. Huang. Preprint, December 2026.
| `Read it on arXiv <https://arxiv.org/abs/2612.05663>`__

Stable laws describe quantities for which a single event may outweigh all the
other ones, like the losses of an insurance company. They are difficult to
work with: most of them have no simple formula, and the notions of mean or
variance may be meaningless. There is however a beautiful way to build them,
due to Raoul LePage. Take the largest event, add the second largest, then the
third, and so on. The sizes of these events are given by points thrown at
random on a line, and such points are very well understood. In this paper, we
use this construction as a bridge. What is known for random points is carried
over to stable laws. We can then say how much a quantity computed from stable
numbers may fluctuate, and how fast a sum of wild random numbers approaches
its limit, even when the average does not exist.

.. rst-class:: paper-related

Related work:
:ref:`When the bell curve fails <paper-stable-clt>`,
:ref:`Paths with large jumps <paper-stable-fclt>`,
:ref:`The hidden dynamics of records <paper-maxfun>`.

.. _paper-conditional:

When a hidden cause links everything
------------------------------------

.. rst-class:: paper-ref

| **Malliavin structure for conditionally independent random variables**
| L. Decreusefond, C. Vuong. Preprint, 2024, new version in November 2026.
| `Read it on HAL <https://hal.science/hal-04531950>`__ | `latest version on arXiv <https://arxiv.org/abs/2611.09772>`__

Two pupils of the same class have marks which go up and down together. They do
not copy one another, they just have the same teacher. Once we know who the
teacher is, the marks are unrelated. Such a hidden cause is everywhere, in
medicine, in economics or in social networks. A few years ago, we developed
with H. Halconruy a tool to measure how a result changes when one of its
random ingredients is modified, provided that the ingredients are independent.
Here, we show that the tool still works in presence of a hidden cause. As an
application, we count small patterns in a large random network in which people
meet by groups of three. Is this number well described by the bell curve? We
find exactly when the answer is yes, and how good the approximation is.

.. rst-class:: paper-related

Related work:
:ref:`Malliavin calculus for independent random variables <independent>`,
:ref:`A loop which looks for holes <paper-simplicial>`,
:ref:`Random networks made of groups <paper-hypergraph>`.

2025
====

.. _paper-maxfun:

The hidden dynamics of records
------------------------------

.. rst-class:: paper-ref

| **Functional analysis of multivariate max-stable distributions**
| B. Costacèque-Cecchi, L. Decreusefond. Preprint, September 2025.
| `Read it on HAL <https://hal.science/hal-05230340>`__

Heat waves, floods, financial crashes: what matters is often the worst case.
The probability laws of the worst cases are well known, but they come with far
fewer tools than the bell curve. The aim of this paper is to fill the gap. The
main idea is to see a record as a snapshot of something which moves. We
construct a random evolution which slowly forgets the old records and creates
new ones, in such a way that the balance is never broken. If we start from a
typical record, then we see a typical record at any later time. The bell curve
has such a companion, and a large part of its theory is based on it. We do the
same for records, in any dimension, by means of random clouds of points. This
is the theory which makes our papers on the speed of convergence possible.

.. rst-class:: paper-related

Related work:
:ref:`Several records at once <paper-maxvec>`,
:ref:`How many packets to complete the sticker album? <paper-coupon>`,
:ref:`Taming the wildest random numbers <paper-lepage>`.

.. _paper-invert:

Can we undo randomness?
-----------------------

.. rst-class:: paper-ref

| **Invertibility of functionals of the Poisson process and applications**
| L. Coutin, L. Decreusefond. The Annals of Probability, 2025.
| `Read it on HAL <https://hal.science/hal-04153437>`__

Take a sequence of events which occur at purely random times, like the clicks
of a Geiger counter. Let us now distort the clock: we speed it up or slow it
down depending on what has been heard so far. If somebody gives you the
distorted sequence, can you recover the original one? Sometimes you can,
sometimes a part of the information is lost for ever. We show that the answer
is given by entropy, the quantity which measures disorder in physics and
information in computer science. It is enough to compare the entropy of the
distorted sequence with the effort spent to distort the clock: when they are
equal, nothing has been lost. This yields a new construction of the Hawkes
processes, in which every event triggers other ones, as in the aftershocks of
an earthquake or the sharing of a message on social networks. It also gives a
new formula for entropy itself.

.. rst-class:: paper-related

Related work:
:ref:`One theorem, many models <diffusive>`,
:ref:`The book: a differential calculus for randomness <book-malliavin>`.

2022
====

.. _book-malliavin:

The book: a differential calculus for randomness
------------------------------------------------

.. rst-class:: paper-ref

| **Selected Topics in Malliavin Calculus. Chaos, Divergence and So Much More**
| L. Decreusefond. Bocconi & Springer Series, 10, 2022. German edition in 2024.
| `Read more on HAL <https://hal.science/hal-03800742>`__ | `publisher <https://doi.org/10.1007/978-3-031-01311-9>`__ | `German edition <https://hal.science/hal-04276801>`__

If you change the angle of a ramp a little, the ball lands a bit farther. The
derivative tells how much. What if the ball is pushed by random gusts of wind,
and you change one of the gusts? In the seventies, Paul Malliavin invented a
calculus to answer such questions, that is to say, a way to differentiate with
respect to randomness. It has become an essential tool, from the theory of
equations with noise to the computation of risks in finance. This book is an
introduction for students and researchers. It does not aim to be complete. It
rather follows a path through a few topics, among which Brownian motion, its
cousin with a long memory, random points and Stein's method. Most of the
papers on this site rely on one of its chapters.

.. rst-class:: paper-related

Related work:
:ref:`Fractional Brownian motion <fbm>`,
:ref:`Can we undo randomness? <paper-invert>`,
:ref:`When a hidden cause links everything <paper-conditional>`.

Before 2020
===========

.. _independent:

Malliavin calculus for independent random variables
---------------------------------------------------

**Abstract:**
On any denumerable product of probability spaces, we construct a Malliavin gradient and then a divergence and a number operator. This yields a Dirichlet structure which can be shown to approach the usual structures for Poisson and Brownian processes. We obtain versions of almost all the classical functional inequalities in discrete settings which show that the Efron-Stein inequality can be interpreted as a Poincaré inequality or that Hoeffding decomposition of U-statistics can be interpreted as a chaos decomposition. We obtain a version of the Lyapounov central limit theorem for independent random variables without resorting to ad-hoc couplings, thus increasing the scope of the Stein method.


`Read it on HAL <https://hal.science/hal-01565240>`__

.. rst-class:: paper-related

Related work:
:ref:`When a hidden cause links everything <paper-conditional>`.

.. dropdown:: BibTeX

   .. code-block:: bibtex

      @Article{Decreusefond2019,
        author       = {Decreusefond, L. and Halconruy, H.},
        date         = {2019},
        journaltitle = {Stochastic Processes and their Applications},
        title        = {Malliavin and {D}irichlet structures for independent random variables},
        doi          = {10.1016/j.spa.2018.07.019},
        issn         = {0304-4149},
        number       = {8},
        pages        = {2611--2653},
        volume       = {129},
        mrnumber     = {3980139}}

.. _fbm:
   

Fractional Brownian motion
--------------------------

.. module:: fBm
   :synopsis: fractional Brownian motion

In the nineties, statistical evidence, notably in finance and
telecommunications, showed  that Markov processes were to far
away from the observations to be considered as viable models. In particular,
there were strong suspicions that the data exhibit long range dependence. It is
in this context that the fractional Brownian motion, introduced by B. Mandelbrot in the
late sixties and almost forgotten since, enjoyed a new rise of interest. It is a
Gaussian process  with
long range dependence. Consequently, it cannot be a semi-martingale and we
cannot apply the theory of Itô calculus. As we have seen earlier, for the
Brownian motion, the Malliavin divergence generalizes the Itô integral and can
be constructed for the fBm, so it is tempting to view it as an ersatz of a
stochastic integral. Actually, the situation is not simple and depends on what
we call a stochastic integral.

.. image:: ../../_static/fbm02.png
.. image:: ../../_static/fbm08.png


.. note:: Two interesting documents

          - `An introductory chapter   <../../_static/fbm.pdf>`_

          - `My slides of the mini-course during the RMR at Rouen in 2018 <../../_static/rouen.pdf>`_
