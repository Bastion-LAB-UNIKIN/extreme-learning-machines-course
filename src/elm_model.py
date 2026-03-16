# Fichier : src/elm_model.py
import numpy as np

class ExtremeLearningMachine:
    """
    Une implémentation pédagogique de l'Extreme Learning Machine (ELM).
    
    L'objectif est de montrer que l'apprentissage peut être réduit à 
    une simple résolution d'algèbre linéaire.
    """
    
    def __init__(self, n_input_nodes, n_hidden_nodes, n_output_nodes, activation='sigmoid'):
        """
        ÉTAPE 1 : Le Chaos Contrôlé
        On initialise les poids et les biais de la couche cachée au hasard.
        """
        self.n_input_nodes = n_input_nodes
        self.n_hidden_nodes = n_hidden_nodes
        self.n_output_nodes = n_output_nodes
        self.activation = activation
        
        # Poids d'entrée (W) : Connectent l'entrée à la couche cachée
        # Taille : (Nombre d'entrées x Nombre de neurones cachés)
        self.w = np.random.normal(size=(self.n_input_nodes, self.n_hidden_nodes))
        
        # Biais (b) : Un petit décalage pour chaque neurone caché
        # Taille : (Nombre de neurones cachés,)
        self.b = np.random.normal(size=(self.n_hidden_nodes,))
        
        # Beta : Les poids de sortie que nous allons "apprendre"
        self.beta = None

    def _get_activation(self, x):
        """La 'loupe' qui transforme nos données de manière non-linéaire."""
        if self.activation == 'sigmoid':
            return 1 / (1 + np.exp(-x))
        elif self.activation == 'relu':
            return np.maximum(0, x)
        return x

    def fit(self, X, y):
        """
        ÉTAPE 2 & 3 : La Transformation et la Solution Magique
        C'est ici que l'entraînement (ultra-rapide) se produit.
        """
        # --- Étape 2 : Calcul de la matrice H (Hidden Layer Output) ---
        # On multiplie les entrées par les poids aléatoires et on ajoute le biais
        projection = np.dot(X, self.w) + self.b
        H = self._get_activation(projection)
        
        # --- Étape 3 : Calcul de Beta via la Pseudo-Inverse ---
        # On utilise np.linalg.pinv pour calculer la pseudo-inverse de Moore-Penrose.
        # Beta = H_pseudo_inverse * Valeurs_réelles (y)
        H_pinv = np.linalg.pinv(H)
        self.beta = np.dot(H_pinv, y)
        
        print(f"Modèle entraîné ! Taille de Beta : {self.beta.shape}")

    def predict(self, X):
        """
        Prédire de nouvelles valeurs en utilisant les poids Beta calculés.
        """
        if self.beta is None:
            raise Exception("Le modèle doit être entraîné avant de faire des prédictions.")
            
        # On repasse par la couche cachée (H) avec les mêmes poids aléatoires
        H = self._get_activation(np.dot(X, self.w) + self.b)
        
        # La prédiction finale est simplement H multiplié par nos poids Beta optimisés
        return np.dot(H, self.beta)

# --- EXEMPLE RAPIDE D'UTILISATION ---
if __name__ == "__main__":
    # 1. Création de données fictives (100 échantillons, 2 caractéristiques)
    X_train = np.random.rand(100, 2)
    y_train = np.random.rand(100, 1)
    
    # 2. Initialisation de l'ELM (2 entrées, 10 neurones cachés, 1 sortie)
    model = ExtremeLearningMachine(n_input_nodes=2, n_hidden_nodes=10, n_output_nodes=1)
    
    # 3. Entraînement (Instantané !)
    model.fit(X_train, y_train)
    
    # 4. Prédiction
    predictions = model.predict(X_train[:5])
    print("5 premières prédictions :\n", predictions) 
