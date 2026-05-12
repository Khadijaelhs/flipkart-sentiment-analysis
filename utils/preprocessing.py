import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import string

# Initialisation
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# Stop words personnalisés
custom_stopwords = {
    'read', 'more', 'product', 'one', 'get', 'go', 'like', 'use',
    'would', 'also', 'even', 'really', 'just', 'can', 'please',
    'buy', 'good', 'nice', 'great', 'awesome', 'amazing',
    'boat', 'rockerz', 'flipkart', 'thank', 'thanks'
}
stop_words.update(custom_stopwords)

def clean_text(text):
    """Nettoyage du texte"""
    if pd.isna(text):
        return ""
    
    # Conversion en string et minuscules
    text = str(text).lower()
    
    # Suppression des URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)
    
    # Suppression des mentions et hashtags
    text = re.sub(r'@\w+|#\w+', '', text)
    
    # Suppression des caractères non alphabétiques
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Suppression des espaces multiples
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def remove_stopwords(text):
    """Suppression des stop words"""
    words = text.split()
    words = [word for word in words if word not in stop_words and len(word) > 1]
    return ' '.join(words)

def lemmatize_text(text):
    """Lemmatisation"""
    words = text.split()
    words = [lemmatizer.lemmatize(word) for word in words]
    return ' '.join(words)

def preprocess_review(text):
    """Pipeline complet de prétraitement"""
    text = clean_text(text)
    text = remove_stopwords(text)
    text = lemmatize_text(text)
    return text

# Test
if __name__ == "__main__":
    sample = "The product was amazing! I really loved it. Best purchase ever!!!"
    print(f"Original: {sample}")
    print(f"Prétraité: {preprocess_review(sample)}")