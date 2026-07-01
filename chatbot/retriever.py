"""
Document retriever for RAG
"""
from chatbot.rag import rag_system
from chatbot.menu_search import menu_search
from config import Config

class DocumentRetriever:
    @staticmethod
    def retrieve_context(query, query_type='erp'):
        """
        Retrieve relevant context based on query type
        Args:
            query: User query
            query_type: 'erp' or 'general'
        Returns:
            str: Retrieved context
        """
        if query_type == 'erp':
            # Search in knowledge base using RAG
            rag_results = rag_system.search(query, top_k=Config.TOP_K_RESULTS)
            
            if rag_results:
                context_parts = []
                for result in rag_results:
                    context_parts.append(f"- {result['text']}")
                return "\n".join(context_parts)
            
            # If no RAG results, try menu search
            menus = menu_search.search_menus(query, top_k=3)
            if menus:
                menu_info = []
                for menu in menus:
                    menu_info.append(f"{menu['menu_name']}: {menu['description']}")
                return "\n".join(menu_info)
        
        return None
    
    @staticmethod
    def retrieve_menus(query):
        """
        Retrieve menu information
        Args:
            query: User query
        Returns:
            List of menu dictionaries
        """
        return menu_search.search_menus(query, top_k=Config.TOP_K_RESULTS)

# Global document retriever instance
document_retriever = DocumentRetriever()
