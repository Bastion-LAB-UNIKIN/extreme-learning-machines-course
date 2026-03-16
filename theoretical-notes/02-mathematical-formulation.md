# 02. Formulation Mathématique : Sous le capot de l'ELM

Si l'ELM est si rapide, c'est parce qu'il transforme un problème d'apprentissage complexe en un simple problème de **résolution d'équations linéaires**.

## 1. L'Équation de base

Imaginez que nous avons $N$ exemples d'entraînement. Pour un réseau de neurones à une seule couche cachée, la sortie est représentée par cette formule :

![equation](image-1.png)
---

## 2. Le passage aux Matrices (La vision globale)

Pour aller plus vite, on ne calcule pas les exemples un par un. On regroupe tout dans des grands tableaux appelés **Matrices**. L'équation devient alors :

![matrices](image-2.png)
---

## 3. La Solution Magique : La Pseudo-Inverse

![pseudo](image-3.png)

### Pourquoi c'est révolutionnaire ?

- **Zéro itération :** On ne fait pas de boucles "for" pendant 100 époques. On fait un seul calcul de multiplication matricielle.
- **Précision :** Mathématiquement, cette méthode trouve la solution qui minimise l'erreur globale (les moindres carrés) de la manière la plus stable possible.

---

## 4. En résumé : L'algorithme en 3 lignes de code

![algo](image.png)
---

> **Le savais-tu ?** La pseudo-inverse est si puissante qu'elle permet à l'ELM d'apprendre des milliers de données en quelques millisecondes là où un réseau classique (MLP) mettrait plusieurs minutes à converger.

---