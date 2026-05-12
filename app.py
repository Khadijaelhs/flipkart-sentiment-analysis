from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# Mots-clés complets pour l'analyse
POSITIFS = {
    'excellent', 'super', 'genial', 'génial', 'parfait', 'parfaite', 'incroyable',
    'formidable', 'fantastique', 'merveilleux', 'exceptionnel', 'satisfait',
    'content', 'ravi', 'bon', 'bien', 'superbe', 'top', 'cool', 'qualité',
    'recommandé', 'recommande', 'adore', 'adoré', 'magnifique', 'sublime',
    'extraordinaire', 'brillant', 'great', 'awesome', 'amazing', 'perfect',
    'wonderful', 'fantastic', 'incredible', 'outstanding', 'love', 'like',
    'good', 'nice', 'best', 'satisfied', 'happy', 'pleased', 'worth', 'value'
}

NEGATIFS = {
    'mauvais', 'mauvaise', 'null', 'nul', 'nulle', 'déçu', 'déçue', 'décevant',
    'horrible', 'catastrophique', 'affreux', 'inacceptable', 'défectueux',
    'casse', 'cassé', 'abîmé', 'problème', 'erreur', 'défaut', 'panne',
    'médiocre', 'trop cher', 'déteste', 'déception', 'inutile', 'gaspillage',
    'bad', 'poor', 'terrible', 'awful', 'useless', 'waste', 'broken',
    'defective', 'issue', 'problem', 'uncomfortable', 'pain', 'hate', 'regret',
    'disappointed', 'worst', 'not working', 'cher', 'déçu'
}

NEUTRES = {
    'moyen', 'moyenne', 'correct', 'acceptable', 'suffisant', 'passable',
    'standard', 'normal', 'ordinaire', 'basique', 'average', 'ok', 'okay',
    'decent', 'fine', 'mediocre', 'not bad', 'fair'
}

# Dictionnaires pour l'affichage
sentiment_colors = {
    'positif': '#90EE90',
    'neutre': '#87CEEB',
    'negatif': '#FFB6C1'
}
sentiment_icons = {
    'positif': '😊',
    'neutre': '😐',
    'negatif': '😞'
}
sentiment_labels = {
    'positif': 'POSITIF 😊',
    'neutre': 'NEUTRE 😐',
    'negatif': 'NÉGATIF 😞'
}

def analyser_sentiment(texte):
    """Analyse le sentiment d'un texte de façon fiable"""
    texte = texte.lower()
    
    # Compter les mots dans chaque catégorie
    nb_positif = 0
    nb_negatif = 0
    nb_neutre = 0
    
    for mot in POSITIFS:
        if mot in texte:
            nb_positif += 1
    
    for mot in NEGATIFS:
        if mot in texte:
            nb_negatif += 1
    
    for mot in NEUTRES:
        if mot in texte:
            nb_neutre += 1
    
    # Cas spéciaux pour les très courts textes
    mots = texte.split()
    if len(mots) <= 2:
        # Vérifier explicitement les mots courts
        if texte in ['mauvaise', 'null', 'nul', 'mauvais', 'nulle']:
            return 'negatif', 0.95
        if texte in ['excellent', 'super', 'parfait', 'genial']:
            return 'positif', 0.95
        if texte in ['moyen', 'correct', 'ok']:
            return 'neutre', 0.80
    
    # Décision
    if nb_negatif > nb_positif and nb_negatif > 0:
        return 'negatif', min(0.95, 0.6 + nb_negatif * 0.1)
    elif nb_positif > nb_negatif and nb_positif > 0:
        return 'positif', min(0.95, 0.6 + nb_positif * 0.05)
    elif nb_neutre > 0:
        return 'neutre', 0.70
    else:
        return 'neutre', 0.60

# Statistiques
stats = {'positif': 0, 'neutre': 0, 'negatif': 0, 'total': 0}

@app.route('/')
def landing():
    return render_template('landing.html')

@app.route('/analysis')
def analysis():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    texte = request.form.get('review', '')
    
    if not texte or len(texte.strip()) < 2:
        return jsonify({'error': 'Veuillez entrer un avis valide'}), 400
    
    print(f"\n🔍 Analyse: '{texte}'")
    
    sentiment, confiance = analyser_sentiment(texte)
    
    print(f"   Résultat: {sentiment.upper()} (confiance: {confiance:.0%})")
    
    # Mettre à jour les stats
    stats[sentiment] += 1
    stats['total'] += 1
    
    return jsonify({
        'sentiment': sentiment,
        'sentiment_label': sentiment_labels.get(sentiment, sentiment.upper()),
        'color': sentiment_colors.get(sentiment, '#87CEEB'),
        'icon': sentiment_icons.get(sentiment, '🎧'),
        'original_text': texte[:200],
        'confidence': confiance
    })

@app.route('/stats')
def get_stats():
    return jsonify({
        'positif': stats['positif'],
        'neutre': stats['neutre'],
        'negatif': stats['negatif'],
        'total': stats['total']
    })

if __name__ == '__main__':
    print("="*50)
    print("🚀 Flipkart Sentiment Analysis")
    print("📍 http://127.0.0.1:5000/analysis")
    print("="*50)
    app.run(debug=True, port=5000)
