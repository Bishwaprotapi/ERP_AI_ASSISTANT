"""
Embedding generation using Sentence Transformers
"""
from sentence_transformers import SentenceTransformer
import numpy as np
from config import Config
import os

class EmbeddingGenerator:
    def __init__(self):
        self.model_name = Config.EMBEDDING_MODEL
        self.device = Config.EMBEDDING_DEVICE
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load the embedding model"""
        try:
            self.model = SentenceTransformer(self.model_name, device=self.device)
            print(f"Loaded embedding model: {self.model_name}")
        except Exception as e:
            print(f"Error loading embedding model: {e}")
            raise
    
    def generate_embedding(self, text):
        """
        Generate embedding for a single text
        Args:
            text: Input text
        Returns:
            np.ndarray: Embedding vector
        """
        if self.model is None:
            self._load_model()
        
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding
    
    def generate_embeddings_batch(self, texts):
        """
        Generate embeddings for multiple texts
        Args:
            texts: List of input texts
        Returns:
            np.ndarray: Matrix of embedding vectors
        """
        if self.model is None:
            self._load_model()
        
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        return embeddings

# Global embedding generator instance
embedding_generator = EmbeddingGenerator()
