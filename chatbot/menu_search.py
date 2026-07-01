"""
ERP Menu Search functionality
"""
from database.db import db
import re

class MenuSearch:
    @staticmethod
    def search_menus(query, top_k=5):
        """
        Search for ERP menus based on query
        Args:
            query: Search query
            top_k: Number of results to return
        Returns:
            List of menu dictionaries
        """
        # Extract keywords from query
        keywords = MenuSearch._extract_keywords(query)
        
        # Search in database
        if keywords:
            # Build SQL query with keyword matching
            keyword_conditions = []
            params = []
            
            for keyword in keywords:
                keyword_conditions.append("(menu_name LIKE ? OR description LIKE ? OR keywords LIKE ?)")
                params.extend([f'%{keyword}%', f'%{keyword}%', f'%{keyword}%'])
            
            query_sql = f"""
                SELECT * FROM erp_menus
                WHERE {' OR '.join(keyword_conditions)}
                ORDER BY 
                    CASE 
                        WHEN menu_name LIKE ? THEN 1
                        WHEN description LIKE ? THEN 2
                        ELSE 3
                    END
                LIMIT ?
            """
            params.extend([f'%{keywords[0]}%', f'%{keywords[0]}%', top_k])
            
            results = db.execute_query(query_sql, params, fetch_all=True)
        else:
            # If no keywords, return all menus
            query_sql = "SELECT * FROM erp_menus LIMIT ?"
            results = db.execute_query(query_sql, (top_k,), fetch_all=True)
        
        # Convert to list of dictionaries
        menus = []
        for row in results:
            menus.append({
                'id': row['id'],
                'menu_name': row['menu_name'],
                'menu_path': row['menu_path'],
                'module': row['module'],
                'description': row['description'],
                'keywords': row['keywords']
            })
        
        return menus
    
    @staticmethod
    def _extract_keywords(query):
        """Extract keywords from query"""
        # Remove common words and extract meaningful terms
        stop_words = {'the', 'a', 'an', 'is', 'are', 'where', 'how', 'what', 'find', 'search', 'look', 'for', 'menu', 'erp'}
        
        # Simple tokenization
        words = re.findall(r'\w+', query.lower())
        keywords = [word for word in words if word not in stop_words and len(word) > 2]
        
        return keywords

# Global menu search instance
menu_search = MenuSearch()
