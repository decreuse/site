********************************
Module FAT du MPRO, session 2025
********************************


Livre de référence
##################

Voici :download:`le livre de référence  <../../_files/mpro/decreusefondmoyal.pdf>`, il va bien au delà du programme du module.


.. parsed-literal::
   
	 Author = Decreusefond, L. and Moyal, P.,
	 Publisher = Hermes,
	 Title = Mod{\'e}lisation et Analyse Stochastiques Des Syst{\`e}mes de T{\'e}l{\'e}communications,
	 Year = 2011

Velib
=====

.. figure:: velib_photo.jpg
   :width: 70%
   :align: center
   :alt: Vélib

---

Rouen
=====

.. figure:: rouen.jpeg
   :width: 70%
   :align: center
   :alt: Rouen

---

Objectifs
=========

Mission principale
------------------
Écrire un code Python qui permette d'estimer la probabilité d'être vide pour chaque station, à l'état stationnaire.

---

Compétences à acquérir
======================

- **Modélisation (M)** : Construire un modèle markovien d'un système physique, identifier les paramètres pertinents.
- **Calibration (I)** : Estimation, précision, échelle de temps.
- **Calcul (SF)** : Utiliser les formules analytiques à bon escient, les implémenter.
- **Simulation (SF)** : Programmer un simulateur d'un processus de Markov, estimation des quantités d'intérêt, précision des résultats.

---

Modalités
=========

- Groupes de 1-2 personnes.
- Note : rapport + soutenance.

---

Ressources
==========

.. warning::

   - `Python <http://www.python.org>`_
   - `Sage <http://www.sagemath.fr>`_
   - `LaTeX <http://latex-project.org/ftp.html>`_
   - `LibreOffice <http://fr.libreoffice.org>`_
   - `La page avec les paramètres de simulation et pour déposer vos rapports <https://partage.imt.fr/index.php/s/xrLKdeDX32w7Hqw>`_ (en .ipynb et/ou en pdf) et vos slides de soutenance.

---

Étapes
======

1. Construire le modèle.
2. Faire l'analyse théorique de la probabilité stationnaire pour 1 vélo et 5 stations
   en vous aidant `de la section 2.3 du  livre de Kelly et Yudovina <https://partage.imt.fr/index.php/s/HdimFZnWWTs5mmz>`_
3. Écrire le programme de simulation et vérifier que les probabilités stationnaires théoriques correspondent à celles qui sont simulées.
4. Faire tourner le programme pour 100 vélos et 5 stations avec les paramètres donnés dans le fichier.
5. Déposez votre fichier ipynb dans le répertoire Rapports de l'adresse ci-dessus (le partage est configuré de sorte que vous ne voyez pas les fichiers des autres groupes. Indiquez clairement les auteurs du fichier et choisissez un nom de fichier sous la forme Nom1_nom2 ).
6. Même procédure pour les documents de soutenance.


Annales
#######

- :download:`Session 2016 <../../_files/mpro/exam_2016.pdf>`
- :download:`Session 2017 <../../_files/mpro/exam_2017.pdf>`
- :download:`Session 2018 <../../_files/mpro/exam_2019.pdf>`

 D'autres à venir.
