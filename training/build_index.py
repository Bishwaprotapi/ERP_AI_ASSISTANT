"""
Build FAISS index from document chunks
"""
from chatbot.rag import rag_system
from chatbot.embeddings import embedding_generator
from database.db import db
import json

class IndexBuilder:
    def __init__(self):
        self.rag_system = rag_system
    
    def build_index_from_database(self):
        """
        Build FAISS index from database chunks
        Returns:
            int: Number of chunks indexed
        """
        # Get all chunks
        query = """
            SELECT dc.id, dc.content, d.filename, d.category
            FROM document_chunks dc
            JOIN documents d ON dc.document_id = d.id
        """
        results = db.execute_query(query, fetch_all=True)
        
        if not results:
            print("No chunks found in database")
            return 0
        
        texts = []
        metadata_list = []
        
        for row in results:
            texts.append(row['content'])
            metadata_list.append({
                'text': row['content'],
                'metadata': {
                    'chunk_id': row['id'],
                    'filename': row['filename'],
                    'category': row['category']
                }
            })
        
        # Add to RAG system
        self.rag_system.add_documents(texts, metadata_list)
        
        print(f"Built index with {len(texts)} chunks")
        return len(texts)
    
    def build_index_from_knowledge_base(self):
        """
        Build FAISS index from knowledge base JSON files
        Returns:
            int: Number of entries indexed
        """
        from config import Config
        import os
        
        kb_path = Config.KNOWLEDGE_BASE_PATH
        texts = []
        metadata_list = []
        
        # Read all JSON files in knowledge base
        for filename in os.listdir(kb_path):
            if filename.endswith('.json'):
                file_path = os.path.join(kb_path, filename)
                category = filename.replace('.json', '')
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    
                    if isinstance(data, list):
                        for item in data:
                            if isinstance(item, dict):
                                content = item.get('content', '')
                                title = item.get('title', '')
                                
                                if content:
                                    texts.append(content)
                                    metadata_list.append({
                                        'text': content,
                                        'metadata': {
                                            'category': category,
                                            'title': title,
                                            'source': 'knowledge_base'
                                        }
                                    })
                except Exception as e:
                    print(f"Error reading {filename}: {e}")
        
        if texts:
            self.rag_system.add_documents(texts, metadata_list)
            print(f"Built index from knowledge base with {len(texts)} entries")
            return len(texts)
        
        print("No entries found in knowledge base")
        return 0
    
    def rebuild_index(self):
        """
        Rebuild entire index from scratch
        Returns:
            dict: Statistics
        """
        # Clear existing index
        self.rag_system._create_empty_index()
        
        # Build from database
        db_count = self.build_index_from_database()
        
        # Build from knowledge base
        kb_count = self.build_index_from_knowledge_base()
        
        return {
            'database_chunks': db_count,
            'knowledge_base_entries': kb_count,
            'total': db_count + kb_count
        }

# Global index builder instance
index_builder = IndexBuilder()

if __name__ == '__main__':
    builder = IndexBuilder()
    stats = builder.rebuild_index()
    print(f"Index rebuild complete: {stats}")
