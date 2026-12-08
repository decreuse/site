=================
Wireless networks
=================

Where will the users be tomorrow? Where are the obstacles, and which antennas
will disturb each other? Nobody knows, but an operator has to decide today how
many antennas, drones or satellites must be bought. Probability is the natural
tool to make such decisions, and the recipe is always the same: we describe
the network by a random cloud of points, and then we look for a formula which
is simple enough to be used by an engineer.

These papers apply the theory which is developed on the other pages, about
:doc:`clouds of points <../Topology/topo>` and :doc:`the quality of
approximations <../Stein/stein>`. Conversely, several theoretical questions
were born here.

The papers are listed below, the most recent first.

2026
====

.. _paper-satellite:

How much capacity should we send to space?
------------------------------------------

.. rst-class:: paper-ref

| **Statistically Robust Resource Block Allocation for Satellite Communications**
| C. Manapragada, L. Decreusefond, P. Martins. Preprint, June 2026.
| `Read it on HAL <https://hal.science/hal-05638541>`__

Once a satellite has been launched, it is too late to find out that it is too
small. And if it is too large, a lot of money has been wasted. The main
unknown is the weather. Rain and clouds weaken the signal, so that every
customer under the clouds needs more resources at the same time. How far do
the customers suffer together? Nobody knows precisely, and this matters a lot.
In one of our scenarios, the capacity which is required increases by about one
half when bad conditions extend over the whole area instead of a few streets.
We propose two ways to choose the capacity when this is taken into account.
The first one relies on simulations. The second one is a formula which is
cautious by design: it never underestimates the risk of overload.

.. rst-class:: paper-related

Related work:
:ref:`Choosing the right size for a network <paper-uplink>`,
:ref:`Swarms of drones <paper-uav>`.

2024
====

.. _paper-ris:

Mirrors for mobile phones
-------------------------

.. rst-class:: paper-ref

| **Performance analysis of a RIS-assisted communications**
| H. Adrat, L. Decreusefond, P. Martins. Valuetools, 2024.
| `Read it on HAL <https://hal.science/hal-04665847>`__

The waves which will be used by the next generations of mobile phones carry a
lot of data, but a bus or a tree is enough to stop them. Engineers have had an
elegant idea, which is to cover some walls with smart mirrors. They reflect
the signal towards the user, around the obstacle. Before covering our cities
with such devices, it would be wise to know whether they are worth it. We
consider a simplified street, with obstacles and phones placed at random along
a line and a mirror on the side of a building. This is simple enough for the
calculations to be possible. We can then compute the probability that a phone
is well served, with all the other communications taken into account.

.. rst-class:: paper-related

Related work:
:ref:`The shadow of buildings <paper-blockage>`,
:ref:`How random is a cloud of points? <paper-cox>`.

.. _paper-uav:

Swarms of drones
----------------

.. rst-class:: paper-ref

| **Modeling UAV Swarm Deployment Based on Sibuya Process**
| B. Liu, H. Hu, L. Decreusefond, H. Zhao. IEEE Communications Letters, 2024.
| `Read it on HAL <https://hal.science/hal-04665853>`__

When a concert gathers fifty thousand people, the usual antennas are
overwhelmed. A swarm of drones may come to the rescue and bring additional
capacity where it is needed. How many drones should we plan? The population is
spread very unevenly, with a few huge crowds and a lot of small groups, and
the swarms should be as well. The usual models do not allow for such
differences. They underestimate how much the drones disturb one another, and
they recommend too few of them. We use instead a model in which the size of a
swarm may be huge. It comes from our theoretical work on stable clouds of
points, and it is still simple enough to obtain formulas for the quality of
service.

.. rst-class:: paper-related

Related work:
:ref:`Crowds of unpredictable size <paper-das>`,
:ref:`How much capacity should we send to space? <paper-satellite>`.

2022
====

.. _paper-blockage:

The shadow of buildings
-----------------------

.. rst-class:: paper-ref

| **A User Centric Blockage Model for Wireless Networks**
| F. Baccelli, B. Liu, L. Decreusefond, R. Song. IEEE Transactions on Wireless Communications, 2022.
| `Read it on HAL <https://hal.science/hal-03646854>`__

Stand in a street and look around: the building in front of you hides a whole
part of the city. For a phone, this is a nuisance and a blessing. The building
stops the signal of some antennas, but also the interference from many others.
All the antennas in its shadow disappear together, and this fact is neglected
by most of the models. We look at the city from the point of view of the
phone. We follow the directions around it, and divide them again and again as
we look further away, since a nearby obstacle hides more than a distant one.
We can then compute the quality of the signal. Moreover, we show that these
shadows may be turned into an advantage: a phone which finds a blocked
direction learns something on the neighbouring ones, hence it may find a good
antenna faster.

.. rst-class:: paper-related

Related work:
:ref:`Mirrors for mobile phones <paper-ris>`,
:ref:`A loop which looks for holes <paper-simplicial>`.

2021
====

.. _paper-uplink:

Choosing the right size for a network
-------------------------------------

.. rst-class:: paper-ref

| **Uplink Dimensioning Over Log-Normal Shadowing for OMA and NOMA Schemes**
| B. Liu, P. Martins, L. Decreusefond, J.-S. Gomez, R. Song. IEEE Transactions on Vehicular Technology, 2021.
| `Read it on HAL <https://hal.science/hal-03199625>`__

When you send a photo, your phone needs a slice of the radio spectrum, which
is rare and expensive. An operator must buy enough of it, so that nearly
everybody is served, but not too much. We study this problem for two ways of
sharing the spectrum. In the first one, each phone has its own slice. In the
second one, several phones use the same slice and the antenna has to
disentangle their voices. The users who are actually served are not spread
evenly, so that the standard model is questionable. We prove that, in the
limit, their positions are nevertheless as simple as possible. Thanks to this
result, we obtain the number of slices which are required, and bounds which
are quick to compute.

.. rst-class:: paper-related

Related work:
:ref:`How much capacity should we send to space? <paper-satellite>`,
:ref:`How random is a cloud of points? <paper-cox>`,
:ref:`How far is a queue from its idealized version? <paper-queue>`.

2020
====

.. _paper-tdd:

A reversible lane for data
--------------------------

.. rst-class:: paper-ref

| **Dynamic-TDD Interference Tractability Approaches and Performance Analysis in Macro-Cell and Small-Cell Deployments**
| J. Rachad, R. Nasri, L. Decreusefond. Annals of Telecommunications, 2020.
| `Read it on HAL <https://hal.science/hal-02623938>`__

On some bridges, the central lane is open in one direction in the morning and
in the other one in the evening. Mobile networks may do the same: the same
channel carries the data to the phones or from the phones, according to the
needs. The trouble is that each antenna makes its own choice. If one of them
is sending while its neighbour is listening, the first one covers the voice of
the phones that the second one tries to hear. Is it worth it? We construct a
model of this interference, both for large antennas and for dense networks of
small ones. We compute the quality of the signal at each place, in both
directions, and compare this flexible system with the traditional one.

.. rst-class:: paper-related

Related work:
:ref:`Choosing the right size for a network <paper-uplink>`,
:ref:`Do antennas repel each other? <paper-repulsion>`.
