import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import warnings
warnings.filterwarnings('ignore')

# Import du prétraitement
import sys
sys.path.append('.')
from utils.preprocessing import preprocess_review

# Chargement des données
print("1. Chargement des données...")
df = pd.read_csv('flipkart_data.csv')

# Création des sentiments
def get_sentiment(rating):
    if rating >= 4:
        return 'positif'
    elif rating == 3:
        return 'neutre'
    else:
        return 'negatif'

df['sentiment'] = df['rating'].apply(get_sentiment)

# Nettoyage des avis vides
df = df.dropna(subset=['review'])
df = df[df['review'].str.strip() != '']

print(f"Données chargées: {len(df)} avis")

# Prétraitement des avis
print("\n2. Prétraitement des textes...")
df['clean_review'] = df['review'].apply(preprocess_review)

# Suppression des avis vides après prétraitement
df = df[df['clean_review'].str.strip() != '']
print(f"Après prétraitement: {len(df)} avis")

# Préparation des features
print("\n3. Extraction des features...")
X = df['clean_review']
y = df['sentiment']

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.95
)

X_tfidf = vectorizer.fit_transform(X)
print(f"Features créées: {X_tfidf.shape[1]}")

# Split des données
X_train, X_test, y_train, y_test = train_test_split(
    X_tfidf, y, test_size=0.2, random_state=42, stratify=y
)

print(f"Training set: {X_train.shape[0]} samples")
print(f"Test set: {X_test.shape[0]} samples")

# Entraînement des modèles
print("\n4. Entraînement des modèles...")

models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'Naive Bayes': MultinomialNB(),
    'SVM': SVC(kernel='linear', random_state=42)
}

results = {}
best_model = None
best_accuracy = 0

for name, model in models.items():
    print(f"\nEntraînement de {name}...")
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    results[name] = {
        'model': model,
        'accuracy': accuracy,
        'predictions': y_pred,
        'report': classification_report(y_test, y_pred, output_dict=True)
    }
    
    print(f"Accuracy: {accuracy:.4f}")
    
    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model
        best_model_name = name

print(f"\n✅ Meilleur modèle: {best_model_name} avec accuracy {best_accuracy:.4f}")

# Sauvegarde du meilleur modèle et du vectorizer
print("\n5. Sauvegarde des modèles...")
joblib.dump(best_model, 'models/sentiment_model.pkl')
joblib.dump(vectorizer, 'models/vectorizer.pkl')
print("✅ Modèles sauvegardés!")

# Visualisation des performances
print("\n6. Génération des visualisations...")

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
colors = ['#FF69B4', '#87CEEB', '#FFB6C1']

for idx, (name, result) in enumerate(results.items()):
    cm = confusion_matrix(y_test, result['predictions'], 
                         labels=['positif', 'neutre', 'negatif'])
    sns.heatmap(cm, annot=True, fmt='d', ax=axes[idx],
               xticklabels=['Positif', 'Neutre', 'Negatif'],
               yticklabels=['Positif', 'Neutre', 'Negatif'],
               cmap='coolwarm', annot_kws={'size': 10})
    axes[idx].set_title(f'{name}\nAccuracy: {result["accuracy"]:.3f}')
    axes[idx].set_xlabel('Prédit')
    axes[idx].set_ylabel('Réel')

plt.tight_layout()
plt.savefig('static/model_comparison.png', dpi=150, bbox_inches='tight')
plt.show()

# Bar plot des accuracies
plt.figure(figsize=(10, 6))
accuracies = [results[name]['accuracy'] for name in models.keys()]
bars = plt.bar(models.keys(), accuracies, color=colors)
plt.title('Comparaison des Modèles - Accuracy', fontsize=14)
plt.ylabel('Accuracy', fontsize=12)
plt.ylim(0, 1)
for bar, acc in zip(bars, accuracies):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
            f'{acc:.3f}', ha='center', va='bottom', fontsize=11)
plt.savefig('static/accuracy_comparison.png', dpi=150, bbox_inches='tight')
plt.show()

print("\n" + "="*50)
print("ENTRAÎNEMENT TERMINÉ!")
print(f"Meilleur modèle: {best_model_name}")
print(f"Accuracy: {best_accuracy:.4f}")
print("="*50)