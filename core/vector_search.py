import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class VectorSearch:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=5000)
        self.embeddings = None
        self.texts = []

    def build_index(self, texts):
        """Build search index using TF-IDF"""
        self.texts = texts

        # Create TF-IDF vectors
        self.embeddings = self.vectorizer.fit_transform(texts)

        print(f"Built index for {len(texts)} texts")
        return self.embeddings

    def search(self, query, k=5, min_score=0.3):
        """Search for similar texts with minimum score threshold"""
        if self.embeddings is None:
            raise ValueError("Index not built. Call build_index first.")

        # Convert query to TF-IDF vector
        query_vector = self.vectorizer.transform([query])

        # Calculate cosine similarity
        similarities = cosine_similarity(query_vector, self.embeddings).flatten()

        # Get results above threshold
        results = []
        for idx, score in enumerate(similarities):
            if score >= min_score:
                results.append({
                    'text': self.texts[idx],
                    'score': float(score),
                    'index': int(idx)
                })

        # Sort by score (highest first)
        results.sort(key=lambda x: x['score'], reverse=True)

        # Return top k results
        return results[:k]