:orphan:


Convergence en loi, exemples
============================

-  Illustrer graphiquement la convergence binomiale - Poisson
-  Illustrer graphiquement la convergence binomiale - Gaussienne

Estimation de pi
----------------

On tire des points :math:`(U_i,V_i)` uniformément dans le carré
:math:`[0,1]\times [0,1]`. D’après la loi forte des grands nombres

.. math::  \frac{1}{N} \sum_{i=1}^N \mathbf 1_{\{U_i^2+V_i^2\le 1\}}\longrightarrow \frac{\pi}{4}

-  Evaluer en fonction de différentes valeurs :math:`N`, l’approximation
   de :math:`\pi` en précisant les intervalles de confiance

Processus de branchement
------------------------

On pose

.. math:: Z_0=1 \text{ et } Z_{n+1}=\sum_{j=1}^{Z_n} X_{n,j}

où les :math:`(X_{n,j}, n\ge 1, j\ge 1)` sont des variables aléatoires
indépendantes de loi de Poisson de paramètre :math:`\lambda >1`

-  Montrer empiriquement que :math:`\lambda^{-n}Z_n` tend vers une
   variables aléatoire non dégénérée donc on essaiera d’estimer la
   moyenne et la variance

