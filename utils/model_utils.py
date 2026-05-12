import joblib
import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
import seaborn as sns

class SentimentAnalyzer:
    """Classe pour l'analyse de sentiment"""
    
    def __init__(self, model_path='models/sentiment_model.pkl', 
                 vectorizer_path='models/vectorizer.pkl'):
        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vectorizer_path)
        self.sentiment_labels = ['negatif', 'neutre', 'positif']
        
    def predict(self, text):
        """Prédire le sentiment d'un texte"""
        from utils.preprocessing import preprocess_review
        
        clean_text = preprocess_review(text)
        vectorized = self.vectorizer.transform([clean_text])
        prediction = self.model.predict(vectorized)[0]
        
        # Probabilités
        if hasattr(self.model, 'predict_proba'):
            probs = self.model.predict_proba(vectorized)[0]
            confidence = max(probs)
            prob_dict = dict(zip(self.model.classes_, probs))
        else:
            confidence = 0.5
            prob_dict = {prediction: 0.5}
        
        return {
            'sentiment': prediction,
            'confidence': float(confidence),
            'probabilities': prob_dict,
            'processed_text': clean_text
        }
    
    def predict_batch(self, texts):
        """Prédire le sentiment pour plusieurs textes"""
        results = []
        for text in texts:
            results.append(self.predict(text))
        return results
    
    def get_model_info(self):
        """Obtenir les informations du modèle"""
        return {
            'model_type': type(self.model).__name__,
            'features': len(self.vectorizer.get_feature_names_out()),
            'classes': self.sentiment_labels
        }

# Fonction utilitaire pour évaluer sur un petit dataset de test
def quick_evaluate(samples, labels):
    """Évaluation rapide sur des échantillons"""
    analyzer = SentimentAnalyzer()
    predictions = analyzer.predict_batch(samples)
    predicted_labels = [p['sentiment'] for p in predictions]
    
    accuracy = accuracy_score(labels, predicted_labels)
    report = classification_report(labels, predicted_labels)
    
    print(f"Accuracy: {accuracy:.4f}")
    print("\nClassification Report:")
    print(report)
    
    return accuracy, report