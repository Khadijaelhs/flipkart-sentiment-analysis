import re

# Mots-clés pour chaque sentiment (français + anglais)
POSITIVE_KEYWORDS = {
    # Français
    'excellent', 'super', 'genial', 'génial', 'parfait', 'parfaite', 'incroyable',
    'formidable', 'fantastique', 'merveilleux', 'remarquable', 'exceptionnel',
    'satisfait', 'satisfaite', 'content', 'contente', 'ravi', 'ravie',
    'bon', 'bonne', 'bien', 'agréable', 'superbe', 'top', 'cool',
    'impressionnant', 'qualité', 'recommandé', 'recommande', 'adore', 'adoré',
    'parfaitement', 'utile', 'pratique', 'solide', 'durable', 'performant',
    'rapide', 'fluide', 'stable', 'fiable', 'agréable', 'confortable',
    'magnifique', 'sublime', 'extraordinaire', 'brillant',
    # Anglais
    'excellent', 'super', 'great', 'awesome', 'amazing', 'perfect', 'wonderful',
    'fantastic', 'incredible', 'outstanding', 'brilliant', 'love', 'like',
    'good', 'nice', 'best', 'highly recommend', 'satisfied', 'happy', 'pleased',
    'quality', 'worth', 'value', 'beautiful', 'comfortable', 'stylish', 'cool'
}

NEGATIVE_KEYWORDS = {
    # Français
    'mauvais', 'mauvaise', 'null', 'nul', 'nulle', 'déçu', 'déçue', 'décevant',
    'horrible', 'épouvantable', 'catastrophique', 'affreux', 'affreuse',
    'inacceptable', 'défectueux', 'défectueuse', 'casse', 'cassé', 'abîmé',
    'problème', 'problèmes', 'erreur', 'défaut', 'défaillance', 'panne',
    'médiocre', 'faible', 'moyen', 'trop cher', 'cher', 'coûteux', 
    'déçu', 'déçue', 'regrette', 'regretter', 'frustrant', 'énervant',
    'lent', 'lente', 'instable', 'peu fiable', 'faible qualité',
    'déteste', 'détesté', 'horreur', 'déception', 'décevant', 'décevante',
    'ne vaut pas', 'inutile', 'gaspillage', 'perte argent',
    # Anglais
    'bad', 'poor', 'terrible', 'awful', 'horrible', 'useless', 'waste',
    'broken', 'defective', 'issue', 'problem', 'uncomfortable', 'pain',
    'hate', 'regret', 'disappointed', 'worst', 'worse', 'cheap',
    'overpriced', 'not working', 'does not work', 'disappointing'
}

NEUTRAL_KEYWORDS = {
    # Français
    'moyen', 'moyenne', 'correct', 'correcte', 'acceptable', 'suffisant',
    'passable', 'standard', 'normal', 'ordinaire', 'basique', 'simple',
    'pas mal', 'ni bon ni mauvais', 'dans la moyenne', 'valeur moyenne',
    # Anglais
    'average', 'ok', 'okay', 'decent', 'fine', 'mediocre', 'not bad',
    'fair', 'acceptable', 'moderate', 'standard', 'ordinary'
}

def analyze_sentiment(text):
    """
    Analyse le sentiment d'un texte de façon fiable
    Retourne: positif, negatif, ou neutre
    """
    text_lower = text.lower()
    
    # Compter les occurrences par catégorie
    positive_score = 0
    negative_score = 0
    neutral_score = 0
    
    # Vérifier les mots positifs
    for word in POSITIVE_KEYWORDS:
        if word in text_lower:
            positive_score += 1
    
    # Vérifier les mots négatifs
    for word in NEGATIVE_KEYWORDS:
        if word in text_lower:
            negative_score += 1
    
    # Vérifier les mots neutres
    for word in NEUTRAL_KEYWORDS:
        if word in text_lower:
            neutral_score += 1
    
    # Cas spéciaux pour les mots simples
    if text_lower in ['mauvaise', 'null', 'nul', 'mauvais', 'nulle']:
        negative_score += 5
    
    # Ajustement pour les textes courts
    words_count = len(text_lower.split())
    if words_count <= 2:
        # Pour les très courts textes, donner plus de poids
        negative_score *= 2
        positive_score *= 1.5
    
    # Décision finale
    if negative_score > positive_score and negative_score > 0:
        return {'sentiment': 'negatif', 'confidence': min(0.95, 0.5 + negative_score * 0.1)}
    elif positive_score > negative_score and positive_score > 0:
        return {'sentiment': 'positif', 'confidence': min(0.95, 0.5 + positive_score * 0.05)}
    elif neutral_score > 0:
        return {'sentiment': 'neutre', 'confidence': 0.75}
    else:
        # Par défaut, neutre
        return {'sentiment': 'neutre', 'confidence': 0.60}

# Exemple de test
if __name__ == "__main__":
    test_phrases = [
        ("excellent produit", "positif"),
        ("mauvaise qualité", "negatif"),
        ("null", "negatif"),
        ("moyen", "neutre"),
        ("je déteste ce produit", "negatif"),
        ("super génial parfait", "positif"),
        ("correct sans plus", "neutre"),
    ]
    
    for phrase, expected in test_phrases:
        result = analyze_sentiment(phrase)
        status = "✓" if result['sentiment'] == expected else "✗"
        print(f"{status} '{phrase}' -> {result['sentiment']} (attendu: {expected})")