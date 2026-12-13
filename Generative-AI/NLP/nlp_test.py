import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample customer messages
raw_docs = [
    "<p>Refund NOT received yet!!   </p>",
    "My refund is still missing.",
    "Great service, thanks so much!"
]

# 1. CLEANING: Lowercase, remove HTML tags and punctuation
def clean_text(text):
    text = text.lower()
    text = re.sub(r"<.*?>", "", text)       # Remove HTML tags
    text = re.sub(r"[^a-z\s]", "", text)    # Keep only letters and spaces
    return " ".join(text.split())           # Remove extra spaces

# 2. TOKENIZATION & SIMPLE STEMMING: Split into words and strip common suffixes
STOP_WORDS = {"is", "so", "yet", "my"}

def tokenize_and_stem(text):
    tokens = text.split()
    processed = []
    for word in tokens:
        if word not in STOP_WORDS:
            # Simple rule-based suffix stripping (illustrating stemming)
            word = re.sub(r"(ing|ed|s)$", "", word)
            processed.append(word)
    return " ".join(processed)

# Run the preprocessing pipeline
cleaned_docs = [tokenize_and_stem(clean_text(doc)) for doc in raw_docs]
print("1. Preprocessed text:", cleaned_docs)

# 3. VECTORIZATION (TF-IDF): Turn tokens into numbers
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(cleaned_docs)

print("\n2. Vocabulary learned:", vectorizer.get_feature_names_out())
print("3. Number vectors (TF-IDF):\n", tfidf_matrix.toarray().round(2))

# 4. MEASURING SIMILARITY: See how computers compare meaning via numbers
similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:3])
print(f"\n4. Similarity between Doc 0 & Doc 1 (both about refunds): {similarity[0][0]:.2f}")
print(f"   Similarity between Doc 0 & Doc 2 (unrelated):          {similarity[0][1]:.2f}")