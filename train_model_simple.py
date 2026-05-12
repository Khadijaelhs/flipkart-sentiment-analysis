import pandas as pd
import numpy as np
import re
import os
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import nltk
import warnings
warnings.filterwarnings('ignore')

# Téléchargement des données NLTK
print("Téléchargement des données NLTK...")
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

print("="*60)
print("ENTRAÎNEMENT DU MODÈLE DE SENTIMENT ANALYSIS")
print("="*60)

# Fonction de prétraitement
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words and len(w) > 1]
    return ' '.join(words)

# Chargement des données
print("\n1. Chargement des données...")
df = pd.read_csv('flipkart_data.csv')
print(f"✅ Données chargées: {len(df)} avis")

# Création des sentiments
def get_sentiment(rating):
    if rating >= 4:
        return 'positif'
    elif rating == 3:
        return 'neutre'
    else:
        return 'negatif'

df['sentiment'] = df['rating'].apply(get_sentiment)
print(f"\nDistribution des sentiments:")
print(df['sentiment'].value_counts())

# Nettoyage
df = df.dropna(subset=['review'])
df = df[df['review'].str.strip() != '']
print(f"✅ Après nettoyage: {len(df)} avis")

# Prétraitement
print("\n2. Prétraitement des textes...")
df['clean_review'] = df['review'].apply(preprocess_text)
df = df[df['clean_review'].str.strip() != '']
print(f"✅ Après prétraitement: {len(df)} avis")

# Feature extraction
print("\n3. Extraction des features...")
vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
X = vectorizer.fit_transform(df['clean_review'])
y = df['sentiment']
print(f"✅ Features créées: {X.shape[1]}")

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print(f"\n📊 Training set: {X_train.shape[0]} samples")
print(f"📊 Test set: {X_test.shape[0]} samples")

# Entraînement
print("\n4. Entraînement des modèles...")
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000),
    'Naive Bayes': MultinomialNB(),
    'SVM': SVC(kernel='linear')
}

results = {}
best_acc = 0
best_model = None
best_name = ""

for name, model in models.items():
    print(f"  → Entraînement de {name}...")
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    results[name] = acc
    print(f"    Accuracy: {acc:.4f}")
    
    if acc > best_acc:
        best_acc = acc
        best_model = model
        best_name = name

print(f"\n✅ MEILLEUR MODÈLE: {best_name} (Accuracy: {best_acc:.4f})")

# Sauvegarde
print("\n5. Sauvegarde des modèles...")
os.makedirs('models', exist_ok=True)
joblib.dump(best_model, 'models/sentiment_model.pkl')
joblib.dump(vectorizer, 'models/vectorizer.pkl')
print("✅ Modèles sauvegardés dans le dossier 'models/'")

# Vérification
print("\n6. Vérification des fichiers sauvegardés...")
model_size = os.path.getsize('models/sentiment_model.pkl')
vectorizer_size = os.path.getsize('models/vectorizer.pkl')
print(f"  sentiment_model.pkl: {model_size} bytes")
print(f"  vectorizer.pkl: {vectorizer_size} bytes")

if model_size > 0 and vectorizer_size > 0:
    print("✅ Fichiers valides!")
else:
    print("❌ Erreur: Les fichiers sont vides!")

# Visualisation
print("\n7. Génération des visualisations...")
os.makedirs('static', exist_ok=True)

# Matrice de confusion
y_pred_best = best_model.predict(X_test)
cm = confusion_matrix(y_test, y_pred_best, labels=['positif', 'neutre', 'negatif'])

plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='coolwarm',
            xticklabels=['Positif', 'Neutre', 'Négatif'],
            yticklabels=['Positif', 'Neutre', 'Négatif'])
plt.title(f'Matrice de Confusion - {best_name}', fontsize=14)
plt.xlabel('Prédit', fontsize=12)
plt.ylabel('Réel', fontsize=12)
plt.tight_layout()
plt.savefig('static/confusion_matrix.png', dpi=150)
print("✅ Matrice de confusion sauvegardée")

# Graphique des accuracies
plt.figure(figsize=(10, 6))
names = list(results.keys())
accuracies = list(results.values())
colors = ['#FFB6C1', '#87CEEB', '#98FB98']
bars = plt.bar(names, accuracies, color=colors)
plt.title('Comparaison des Modèles', fontsize=14)
plt.ylabel('Accuracy', fontsize=12)
plt.ylim(0, 1)
for bar, acc in zip(bars, accuracies):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
             f'{acc:.3f}', ha='center', va='bottom')
plt.savefig('static/accuracy_comparison.png', dpi=150)
print("✅ Graphique de comparaison sauvegardé")

# Rapport de classification
print("\n📊 RAPPORT DE CLASSIFICATION:")
print(classification_report(y_test, y_pred_best))

print("\n" + "="*60)
print("✅ ENTRAÎNEMENT TERMINÉ AVEC SUCCÈS!")
print(f"🏆 Meilleur modèle: {best_name}")
print(f"📈 Accuracy: {best_acc:.4f}")
print("="*60)