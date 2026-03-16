# Extreme Learning Machine (ELM) : Cours Théorique et Pratique

Bienvenue dans ce dépôt dédié à l'**Extreme Learning Machine (ELM)**. Ce projet a pour but de vulgariser cet algorithme d'apprentissage automatique ultra-rapide, souvent utilisé pour les réseaux de neurones à une seule couche cachée (SLFN).

## 🚀 Pourquoi l'ELM ?

Dans l'apprentissage profond classique (Deep Learning), nous utilisons la **rétropropagation du gradient** pour ajuster tous les poids du réseau. C'est un processus :

1. **Lent** (nécessite de nombreuses itérations/époques).
2. **Coûteux** en ressources calculatoires.
3. **Risqué** (blocage dans des minima locaux).

L'**ELM** casse ce paradigme : les poids de la couche cachée sont fixés aléatoirement et **seuls les poids de sortie sont calculés analytiquement**.

## 🧠 Concepts Clés

### 1. Architecture Simple

Un ELM est composé de trois couches :

* **Couche d'entrée :** Reçoit les données brutes.
* **Couche cachée :** Applique une transformation non-linéaire (Sigmoïde, Sinus, etc.) avec des poids (w) et biais (b) aléatoires.
* **Couche de sortie :** Fournit la prédiction finale.

### 2. Le secret de la vitesse : La Pseudo-Inverse

Contrairement aux autres réseaux, l'entraînement d'un ELM est une simple opération d'algèbre linéaire. On cherche à résoudre l'équation :


![alt text](image.png)

## 📂 Structure du Cours

1. **Théorie :** Comprendre les fondements mathématiques.
2. **Implémentation :** Créer un modèle ELM de zéro en Python.
3. **Application :** Prédire des données réelles (ex: Température de l'eau, classification).

---

## 🛠 Installation

```bash
git clone https://github.com/nkishiged/extreme-learning-machine-course.git
cd extreme-learning-machine-course
pip install -r requirements.txt

```

---

*Ce cours est inspiré des travaux de Huang et al. et des modules pédagogiques sur l'intelligence artificielle.*
*Rédigé par l'ingénieur civil informaticien Nkishi Djenga Gédéon de l'Université de Kinshasa.*

https://github.com/mcvta/WaterPythonTemp/
---
