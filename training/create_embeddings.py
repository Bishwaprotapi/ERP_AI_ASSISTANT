"""
Create embeddings for document chunks
"""
from chatbot.embeddings import embedding_generator
from training.chunk_documents import document_chunker
from database.db import db
import os

class EmbeddingCreator:
    def __init__(self):
        self.chunker = document_chunker
    
    def create_embeddings_for_document(self, document_id):
        """
        Create embeddings for a document
        Args:
            document_id: Document ID in database
        Returns:
            int: Number of chunks processed
        """
        # Get document info
        query = "SELECT file_path, file_type FROM documents WHERE id = ?"
        result = db.execute_query(query, (document_id,), fetch_one=True)
        
        if not result:
            print(f"Document {document_id} not found")
            return 0
        
        file_path = result['file_path']
        file_type = result['file_type']
        
        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            return 0
        
        # Chunk document
        chunks = self.chunker.chunk_document(file_path, file_type)
        
        if not chunks:
            print(f"No chunks generated for document {document_id}")
            return 0
        
        # Create embeddings and store
        count = 0
        for i, chunk in enumerate(chunks):
            # Generate embedding
            embedding = embedding_generator.generate_embedding(chunk)
            embedding_id = f"doc_{document_id}_chunk_{i}"
            
            # Store chunk
            query = """
                INSERT INTO document_chunks (document_id, chunk_index, content, embedding_id)
                VALUES (?, ?, ?, ?)
            """
            db.execute_query(query, (document_id, i, chunk, embedding_id))
            count += 1
        
        # Update document status
        update_query = """
            UPDATE documents
            SET processed = TRUE, chunk_count = ?
            WHERE id = ?
        """
        db.execute_query(update_query, (count, document_id))
        
        print(f"Created embeddings for {count} chunks of document {document_id}")
        return count
    
    def create_embeddings_for_all_unprocessed(self):
        """
        Create embeddings for all unprocessed documents
        Returns:
            int: Total number of documents processed
        """
        query = "SELECT id FROM documents WHERE processed = FALSE"
        results = db.execute_query(query, fetch_all=True)
        
        count = 0
        for row in results:
            doc_id = row['id']
            self.create_embeddings_for_document(doc_id)
            count += 1
        
        print(f"Processed {count} unprocessed documents")
        return count

# Global embedding creator instance
embedding_creator = EmbeddingCreator()
