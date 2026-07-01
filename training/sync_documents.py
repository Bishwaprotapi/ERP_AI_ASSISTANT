"""
Sync documents from documents folder to database
"""
from config import Config
import os
from database.db import db
from training.chunk_documents import document_chunker

class DocumentSync:
    def __init__(self):
        self.documents_path = Config.DOCUMENTS_PATH
        self.chunker = document_chunker
    
    def sync_folder(self):
        """
        Sync all documents from documents folder to database
        Returns:
            int: Number of documents synced
        """
        categories = ['SOP', 'Manuals', 'Training', 'Policies']
        count = 0
        
        for category in categories:
            category_path = os.path.join(self.documents_path, category)
            
            if not os.path.exists(category_path):
                continue
            
            for filename in os.listdir(category_path):
                file_path = os.path.join(category_path, filename)
                
                if os.path.isfile(file_path):
                    # Check if already in database
                    query = "SELECT id FROM documents WHERE file_path = ?"
                    result = db.execute_query(query, (file_path,), fetch_one=True)
                    
                    if result:
                        continue
                    
                    # Add to database
                    file_ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'unknown'
                    
                    query = """
                        INSERT INTO documents (filename, file_path, file_type, category)
                        VALUES (?, ?, ?, ?)
                    """
                    db.execute_query(query, (filename, file_path, file_ext, category))
                    count += 1
                    print(f"Synced: {filename}")
        
        print(f"Synced {count} documents")
        return count
    
    def process_synced_documents(self):
        """
        Process all synced documents (chunk and create embeddings)
        Returns:
            int: Number of documents processed
        """
        from training.create_embeddings import embedding_creator
        
        # Get unprocessed documents
        query = "SELECT id FROM documents WHERE processed = FALSE"
        results = db.execute_query(query, fetch_all=True)
        
        count = 0
        for row in results:
            doc_id = row['id']
            embedding_creator.create_embeddings_for_document(doc_id)
            count += 1
        
        print(f"Processed {count} documents")
        return count

# Global document sync instance
document_sync = DocumentSync()

if __name__ == '__main__':
    sync = DocumentSync()
    sync.sync_folder()
    sync.process_synced_documents()
