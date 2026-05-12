import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import os

print("🔄 Réentraînement du modèle avec plus de données négatives...")

# Créer un dataset équilibré
data = [
    # Avis positifs
    ("Excellent produit, je recommande", 5),
    ("Super qualité, très satisfait", 5),
    ("Génial, fonctionne parfaitement", 5),
    ("Très bon rapport qualité prix", 4),
    ("J'adore ce produit", 5),
    ("Parfait pour mon usage", 5),
    ("Qualité exceptionnelle", 5),
    ("Je suis très content", 5),
    
    # Avis négatifs
    ("mauvaise qualité", 1),
    ("null, ne marche pas", 1),
    ("Très déçu, produit nul", 1),
    ("Ne fonctionne pas correctement", 1),
    ("Perte d'argent, à éviter", 1),
    ("Très mauvais, défectueux", 1),
    ("Cher et de mauvaise qualité", 2),
    ("Ne tient pas ses promesses", 2),
    ("Déçu par la qualité", 2),
    ("Produit cassé reçu", 1),
    ("S'est arrêté après 2 jours", 1),
    
    # Avis neutres
    ("Correct sans plus", 3),
    ("Moyen, fait le job", 3),
    ("Acceptable pour le prix", 3),
    ("Ni bon ni mauvais", 3),
]

df = pd.DataFrame(data, columns=["review", "rating"])

def get_sentiment(r):
    if r >= 4:
        return 'positif'
    elif r == 3:
        return 'neutre'
    else:
        return 'negatif'

df['sentiment'] = df['rating'].apply(get_sentiment)

# Prétraitement
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

df['clean'] = df['review'].apply(clean_text)

# Vectorisation
vectorizer = TfidfVectorizer(max_features=500, ngram_range=(1, 2))
X = vectorizer.fit_transform(df['clean'])
y = df['sentiment']

# Entraînement
model = LogisticRegression(max_iter=1000)
model.fit(X, y)

# Sauvegarde
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/sentiment_model.pkl')
joblib.dump(vectorizer, 'models/vectorizer.pkl')

print(f"✅ Modèle réentraîné avec {len(df)} avis")
print(f"Distribution: {df['sentiment'].value_counts().to_dict()}")
print("Test avec 'mauvaise':", model.predict(vectorizer.transform(['mauvaise']))[0])
print("Test avec 'null':", model.predict(vectorizer.transform(['null']))[0])
print("Test avec 'excellent':", model.predict(vectorizer.transform(['excellent']))[0])