from sentence_transformers import SentenceTransformer
import pandas as pd
import numpy as np
import os

class EmbeddingModel:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
        self.documents = []
        self.embeddings = None

    def load_documents(self, data_path):
        """
        Loads documents from the data directory.
        For this example, we'll assume text files or a CSV.
        """
        self.documents = []
        if not os.path.exists(data_path):
            print(f"Data path {data_path} does not exist.")
            return

        # Example: Load from CSV or txt files
        # This is a placeholder implementation
        for filename in os.listdir(data_path):
            if filename.endswith(".txt"):
                with open(os.path.join(data_path, filename), 'r') as f:
                    self.documents.append(f.read())
        
        # If no files found, add some dummy data for testing
        if not self.documents:
            self.documents = [
                "Clinical trial A: Efficacy of Drug X in treating hypertension.",
                "Clinical trial B: Safety profile of Vaccine Y in adolescents.",
                "Clinical trial C: Long-term effects of dietary supplement Z on cholesterol.",
                "Study D: Comparative analysis of surgical techniques for knee replacement."
            ]
            print("Loaded dummy data.")

    def generate_embeddings(self):
        if not self.documents:
            print("No documents to embed.")
            return
        self.embeddings = self.model.encode(self.documents)
        print(f"Generated embeddings for {len(self.documents)} documents.")

    def search(self, query, top_k=3):
        if self.embeddings is None:
            return []
        
        query_embedding = self.model.encode([query])
        # Simple cosine similarity
        similarities = np.dot(self.embeddings, query_embedding.T).flatten()
        # Normalize if needed, but for ranking dot product is fine if vectors are normalized (SentenceTransformers usually are)
        
        top_indices = np.argsort(similarities)[::-1][:top_k]
        results = []
        for idx in top_indices:
            results.append({
                "document": self.documents[idx],
                "score": float(similarities[idx])
            })
        return results
