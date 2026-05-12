from app import analyser_sentiment

print("="*50)
print("TEST DE L'ANALYSEUR DE SENTIMENT")
print("="*50)

tests = [
    ("excellent produit", "positif"),
    ("super qualité", "positif"),
    ("je recommande vivement", "positif"),
    ("mauvaise", "negatif"),
    ("null", "negatif"),
    ("mauvais produit", "negatif"),
    ("je déteste ça", "negatif"),
    ("moyen", "neutre"),
    ("correct sans plus", "neutre"),
    ("acceptable", "neutre"),
]

print("\n{:30} -> {:10} | Résultat".format("Avis", "Attendu"))
print("-"*55)

for texte, attendu in tests:
    sentiment, confiance = analyser_sentiment(texte)
    status = "✓" if sentiment == attendu else "✗"
    print("{:30} -> {:10} | {} ({:.0%})".format(
        texte, attendu, sentiment.upper(), confiance
    ))

print("\n" + "="*50)