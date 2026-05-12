#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script de démarrage pour l'application d'analyse de sentiment Flipkart
"""

import os
import sys
import subprocess

def check_dependencies():
    """Vérifier que toutes les dépendances sont installées"""
    try:
        import flask
        import pandas
        import sklearn
        import nltk
        print("✅ Toutes les dépendances sont installées")
        return True
    except ImportError as e:
        print(f"❌ Dépendance manquante: {e}")
        print("   Installez avec: pip install -r requirements.txt")
        return False

def download_nltk_data():
    """Télécharger les données NLTK nécessaires"""
    import nltk
    try:
        nltk.data.find('tokenizers/punkt')
        nltk.data.find('corpora/stopwords')
        nltk.data.find('corpora/wordnet')
        print("✅ Données NLTK déjà présentes")
    except LookupError:
        print("📥 Téléchargement des données NLTK...")
        nltk.download('punkt')
        nltk.download('stopwords')
        nltk.download('wordnet')
        nltk.download('omw-1.4')
        print("✅ Données NLTK téléchargées")

def check_model():
    """Vérifier que le modèle entraîné existe"""
    if os.path.exists('models/sentiment_model.pkl') and os.path.exists('models/vectorizer.pkl'):
        print("✅ Modèles existants")
        return True
    else:
        print("⚠️ Modèles non trouvés")
        return False

def train_model():
    """Entraîner le modèle si nécessaire"""
    print("\n🔄 Entraînement du modèle en cours...")
    try:
        subprocess.run([sys.executable, 'train_model.py'], check=True)
        print("✅ Modèle entraîné avec succès")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erreur lors de l'entraînement: {e}")
        return False

def create_directories():
    """Créer les dossiers nécessaires"""
    directories = ['models', 'static/css', 'static/js', 'templates', 'utils', 'notebooks']
    for d in directories:
        os.makedirs(d, exist_ok=True)
    print("✅ Dossiers créés")

def main():
    print("="*60)
    print("🎧 FLIPKART SENTIMENT ANALYSIS")
    print("="*60)
    
    # Création des dossiers
    create_directories()
    
    # Vérification des dépendances
    if not check_dependencies():
        sys.exit(1)
    
    # Téléchargement des données NLTK
    download_nltk_data()
    
    # Vérification/Entraînement du modèle
    if not check_model():
        print("\n⚠️ Les modèles n'existent pas. Lancement de l'entraînement...")
        if not train_model():
            print("\n❌ Impossible d'entraîner le modèle. Vérifiez le fichier flipkart_data.csv")
            sys.exit(1)
    else:
        print("✅ Modèles prêts à l'emploi")
    
    # Lancement de l'application
    print("\n" + "="*60)
    print("🚀 Démarrage de l'application...")
    print("📍 Accédez à: http://127.0.0.1:5000")
    print("="*60 + "\n")
    
    from app import app
    app.run(debug=True, port=5000)

if __name__ == '__main__':
    main()