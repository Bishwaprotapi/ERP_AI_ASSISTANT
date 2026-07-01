"""
Conversation management
"""
from database.db import db
import uuid
from datetime import datetime

class ConversationManager:
    @staticmethod
    def create_conversation(user_id=None, language='en'):
        """
        Create a new conversation
        Args:
            user_id: Optional user ID
            language: Language code
        Returns:
            str: Session ID
        """
        session_id = str(uuid.uuid4())
        
        query = """
            INSERT INTO conversations (session_id, user_id, language)
            VALUES (?, ?, ?)
        """
        db.execute_query(query, (session_id, user_id, language))
        
        return session_id
    
    @staticmethod
    def add_message(session_id, role, content):
        """
        Add a message to a conversation
        Args:
            session_id: Session ID
            role: 'user' or 'assistant'
            content: Message content
        """
        # Get conversation ID
        query = "SELECT id FROM conversations WHERE session_id = ?"
        result = db.execute_query(query, (session_id,), fetch_one=True)
        
        if result:
            conversation_id = result['id']
            
            # Add message
            query = """
                INSERT INTO messages (conversation_id, role, content)
                VALUES (?, ?, ?)
            """
            db.execute_query(query, (conversation_id, role, content))
            
            # Update conversation timestamp
            update_query = """
                UPDATE conversations SET updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            """
            db.execute_query(update_query, (conversation_id,))
    
    @staticmethod
    def get_conversation_history(session_id, limit=10):
        """
        Get conversation history
        Args:
            session_id: Session ID
            limit: Maximum number of messages
        Returns:
            List of message dictionaries
        """
        query = """
            SELECT role, content, timestamp
            FROM messages
            WHERE conversation_id = (SELECT id FROM conversations WHERE session_id = ?)
            ORDER BY timestamp DESC
            LIMIT ?
        """
        results = db.execute_query(query, (session_id, limit), fetch_all=True)
        
        messages = []
        for row in reversed(results):
            messages.append({
                'role': row['role'],
                'content': row['content'],
                'timestamp': row['timestamp']
            })
        
        return messages
    
    @staticmethod
    def get_all_conversations(user_id=None, limit=20):
        """
        Get all conversations for a user
        Args:
            user_id: Optional user ID
            limit: Maximum number of conversations
        Returns:
            List of conversation dictionaries
        """
        if user_id:
            query = """
                SELECT session_id, user_id, created_at, updated_at, language
                FROM conversations
                WHERE user_id = ?
                ORDER BY updated_at DESC
                LIMIT ?
            """
            results = db.execute_query(query, (user_id, limit), fetch_all=True)
        else:
            query = """
                SELECT session_id, user_id, created_at, updated_at, language
                FROM conversations
                ORDER BY updated_at DESC
                LIMIT ?
            """
            results = db.execute_query(query, (limit,), fetch_all=True)
        
        conversations = []
        for row in results:
            conversations.append({
                'session_id': row['session_id'],
                'user_id': row['user_id'],
                'created_at': row['created_at'],
                'updated_at': row['updated_at'],
                'language': row['language']
            })
        
        return conversations

# Global conversation manager instance
conversation_manager = ConversationManager()
