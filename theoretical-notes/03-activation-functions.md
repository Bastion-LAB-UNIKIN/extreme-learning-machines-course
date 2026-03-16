# 03. Les Fonctions d'Activation : Donner de la "forme" à l'apprentissage

Dans un réseau **Extreme Learning Machine (ELM)**, les poids d'entrée sont aléatoires. Cependant, si nous n'utilisions pas de fonction d'activation, le réseau ne serait qu'une simple suite de multiplications linéaires. Il serait incapable d'apprendre des courbes ou des frontières complexes entre les données.

## 1. Le rôle de la fonction d'activation

Imaginez que vous essayez de sculpter une statue :

* Les **poids aléatoires** ($W$) et les **biais** ($b$) sont comme des coups de marteau donnés au hasard sur un bloc de pierre.
* La **fonction d'activation** ($G$) est l'outil qui transforme ces impacts bruts en courbes fluides et en formes reconnaissables.

Elle introduit de la **non-linéarité**. C'est grâce à elle que l'ELM peut prédire des ondes sinusoïdales ou classer des données qui ne sont pas séparables par une simple ligne droite.

---

## 2. Les fonctions les plus utilisées dans l'ELM

Voici les trois "loupes" classiques utilisées dans les architectures ELM pour transformer les données dans la couche cachée :

### A. La Sigmoïde (Sigmoid)

C'est la fonction historique la plus célèbre. Elle écrase n'importe quelle valeur d'entrée pour la ramener dans un intervalle entre **0 et 1**.

* **Équation :** $G(x) = \frac{1}{1 + e^{-x}}$
* **Usage :** Idéale pour les problèmes de classification et de probabilités. Elle offre une transition très douce.

### B. La Tangente Hyperbolique (Tanh)

Similaire à la sigmoïde, mais elle centre les données. Les valeurs de sortie sont comprises entre **-1 et 1**.

* **Équation :** $G(x) = \frac{e^x - e^{-x}}{e^x + e^{-x}}$
* **Usage :** Souvent préférée car elle aide à maintenir une moyenne proche de zéro pour les sorties de la couche cachée, ce qui stabilise souvent le calcul de la pseudo-inverse.

### C. Le Rectified Linear Unit (ReLU)

Incontournable en Deep Learning moderne. Si la valeur est négative, elle devient zéro. Si elle est positive, on la garde telle quelle.

* **Équation :** $G(x) = \max(0, x)$
* **Usage :** Très performante pour les grands datasets car elle est extrêmement rapide à calculer (pas d'exponentielle).

---

## 3. Pourquoi l'ELM est-il plus flexible ?

Dans les réseaux classiques (comme le Perceptron Multicouche), le choix de la fonction d'activation est limité : elle doit être **dérivable** pour que la rétropropagation du gradient puisse fonctionner.

Comme l'ELM utilise une solution analytique directe (la pseudo-inverse), nous avons une liberté totale :

1. On peut utiliser des fonctions **non-dérivables**.
2. On peut utiliser des fonctions **en escalier**.
3. On peut même mélanger différentes fonctions d'activation au sein d'une même couche cachée.

---

## 4. Impact sur la matrice H

Pour rappel, la matrice de la couche cachée $H$ est calculée ainsi :


$$H = G(X \cdot W + B)$$

Le choix de $G$ définit la "richesse" de cette matrice. Si $G$ est bien choisie, la pseudo-inverse trouvera des poids de sortie ($\beta$) qui minimisent l'erreur de manière quasi parfaite.

---
