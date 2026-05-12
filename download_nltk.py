import nltk
import ssl

# Désactiver la vérification SSL si nécessaire (pour certains réseaux)
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# Télécharger les données
print("Téléchargement des données NLTK...")
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
print("Téléchargement terminé!")

# Vérification
from nltk.corpus import stopwords
print(f"Stopwords chargés: {len(stopwords.words('english'))} mots")