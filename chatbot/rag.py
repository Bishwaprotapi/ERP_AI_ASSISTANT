"""
RAG (Retrieval Augmented Generation) implementation
"""
import faiss
import pickle
import numpy as np
import os
from config import Config
from chatbot.embeddings import embedding_generator

class RAGSystem:
    def __init__(self):
        self.index_path = Config.FAISS_INDEX_PATH
        self.metadata_path = Config.METADATA_PATH
        self.index = None
        self.metadata = []
        self._load_index()
    
    def _load_index(self):
        """Load FAISS index and metadata"""
        if os.path.exists(self.index_path) and os.path.exists(self.metadata_path):
            try:
                self.index = faiss.read_index(self.index_path)
                with open(self.metadata_path, 'rb') as f:
                    self.metadata = pickle.load(f)
                print(f"Loaded FAISS index with {self.index.ntotal} vectors")
            except Exception as e:
                print(f"Error loading index: {e}")
                self._create_empty_index()
        else:
            self._create_empty_index()
    
    def _create_empty_index(self):
        """Create empty FAISS index"""
        embedding_dim = 384  # Default for all-MiniLM-L6-v2
        self.index = faiss.IndexFlatL2(embedding_dim)
        self.metadata = []
        print("Created empty FAISS index")
    
    def add_documents(self, texts, metadata_list):
        """
        Add documents to the index
        Args:
            texts: List of document texts
            metadata_list: List of metadata dictionaries
        """
        if not texts:
            return
        
        embeddings = embedding_generator.generate_embeddings_batch(texts)
        self.index.add(embeddings.astype('float32'))
        self.metadata.extend(metadata_list)
        self._save_index()
        print(f"Added {len(texts)} documents to index")
    
    def search(self, query, top_k=3):
        """
        Search for relevant documents
        Args:
            query: Search query
            top_k: Number of results to return
        Returns:
            List of tuples (text, metadata, score)
        """
        if self.index.ntotal == 0:
            return []
        
        query_embedding = embedding_generator.generate_embedding(query)
        query_embedding = query_embedding.reshape(1, -1).astype('float32')
        
        scores, indices = self.index.search(query_embedding, min(top_k, self.index.ntotal))
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.metadata):
                results.append({
                    'text': self.metadata[idx]['text'],
                    'metadata': self.metadata[idx]['metadata'],
                    'score': float(score)
                })
        
        return results
    
    def _save_index(self):
        """Save FAISS index and metadata"""
        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        faiss.write_index(self.index, self.index_path)
        with open(self.metadata_path, 'wb') as f:
            pickle.dump(self.metadata, f)
        print("Saved FAISS index and metadata")

# Global RAG system instance
rag_system = RAGSystem()
