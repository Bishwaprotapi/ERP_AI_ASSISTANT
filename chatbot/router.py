"""
Query Router to determine if query is ERP-related or general
"""
import re
from chatbot.menu_search import menu_search

class QueryRouter:
    @staticmethod
    def route_query(query):
        """
        Determine if query is ERP-related or general
        Args:
            query: User query
        Returns:
            str: 'erp' or 'general'
        """
        # ERP-related keywords
        erp_keywords = [
            'menu', 'procurement', 'purchase', 'vendor', 'supplier',
            'hr', 'employee', 'payroll', 'salary', 'finance', 'account',
            'inventory', 'stock', 'warehouse', 'sales', 'order', 'customer',
            'logistics', 'shipping', 'manufacturing', 'production', 'sop',
            'manual', 'policy', 'training', 'erp', 'system', 'module'
        ]
        
        # Check for ERP keywords in query
        query_lower = query.lower()
        for keyword in erp_keywords:
            if keyword in query_lower:
                return 'erp'
        
        # Check if it's a menu search query
        if any(word in query_lower for word in ['find', 'search', 'where', 'how to', 'locate']):
            # Try to search for menus
            menus = menu_search.search_menus(query, top_k=1)
            if menus:
                return 'erp'
        
        # Default to general
        return 'general'
    
    @staticmethod
    def detect_language(query):
        """
        Detect language of query (Bangla or English)
        Args:
            query: User query
        Returns:
            str: 'bn' or 'en'
        """
        # Simple Bangla detection using Unicode range
        bangla_range = range(0x0980, 0x09FF + 1)
        
        for char in query:
            if ord(char) in bangla_range:
                return 'bn'
        
        return 'en'

# Global query router instance
query_router = QueryRouter()
