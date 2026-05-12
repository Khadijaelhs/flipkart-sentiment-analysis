import pandas as pd
import random

# Dataset de base
sample_data = [
    ("Excellent product! The sound quality is amazing. Best purchase ever.", 5),
    ("Average product, does the job but nothing special.", 3),
    ("Very disappointed, product stopped working after 2 weeks.", 1),
    ("Love this headphone! Great bass and comfortable to wear.", 5),
    ("Okay for the price, sound quality is decent.", 3),
    ("Poor sound quality, not worth the money at all.", 2),
    ("Awesome product, value for money. Battery life is superb.", 5),
    ("Not bad, but expected better. Works fine for basic use.", 3),
    ("Terrible product, uncomfortable and poor build quality.", 1),
    ("Very satisfied with this purchase. Sound clarity is top notch.", 5),
    ("Best headphones in this price range. Highly recommended!", 5),
    ("Waste of money, battery doesn't last long.", 2),
    ("Good product for the price, satisfied with the purchase.", 4),
    ("Not comfortable for long hours, but sound is good.", 3),
    ("Amazing bass, love the sound quality!", 5),
    ("Mic doesn't work properly, very disappointed.", 2),
    ("Good build quality and nice design.", 4),
    ("Battery backup is excellent, lasts all day!", 5),
    ("Very bad experience, would not recommend.", 1),
    ("Superb product, must buy for music lovers!", 5),
    ("It was nice product. I like it's design a lot.", 5),
    ("awesome sound quality. Bass and treble are really very clear", 4),
    ("Sound quality is good. But cannot wear it for more than 10 minutes.", 1),
    ("Good product..sound quality is good but bass is not so heavy", 4),
    ("Best budget headset at this price range, buy it during offers", 5)
]

print("Création du dataset...")

# Création du DataFrame
df = pd.DataFrame(sample_data, columns=["review", "rating"])

# Générer 500 avis supplémentaires
print("Génération de 500 avis supplémentaires...")

reviews = []
for i in range(500):
    # Choisir un avis de base aléatoire
    base_review, base_rating = random.choice(sample_data)
    
    # Ajouter des variations
    if base_rating >= 4:
        prefixes = ["Absolutely ", "I love it! ", "Highly recommend! ", "Fantastic! ", ""]
        suffixes = [" Highly recommended!", " Worth every penny!", " Must buy!", ""]
        new_review = random.choice(prefixes) + base_review + random.choice(suffixes)
        # Petite variation de note
        new_rating = random.choice([4, 4, 5, 5, 5])
    elif base_rating == 3:
        prefixes = ["", "Decent ", "Okay ", "Average "]
        suffixes = ["", " It's fine.", " Does the job."]
        new_review = random.choice(prefixes) + base_review + random.choice(suffixes)
        new_rating = random.choice([3, 3, 3, 4])
    else:
        prefixes = ["Terribly ", "Unfortunately ", "Sadly ", ""]
        suffixes = [" Very disappointed.", " Don't buy.", " Waste of money."]
        new_review = random.choice(prefixes) + base_review + random.choice(suffixes)
        new_rating = random.choice([1, 1, 2])
    
    reviews.append({"review": new_review, "rating": new_rating})

df2 = pd.DataFrame(reviews)
df_final = pd.concat([df, df2], ignore_index=True)

# Sauvegarde
df_final.to_csv("flipkart_data.csv", index=False, encoding="utf-8")

print(f"✅ Dataset créé avec {len(df_final)} avis")
print(f"\nDistribution des notes:")
print(df_final['rating'].value_counts().sort_index())
print("\nAperçu:")
print(df_final.head())