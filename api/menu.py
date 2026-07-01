"""
Menu search API endpoint
"""
from flask import Blueprint, request, jsonify
from chatbot.menu_search import menu_search

menu_bp = Blueprint('menu', __name__)

@menu_bp.route('/api/menu/search', methods=['GET'])
def search_menu():
    """
    Search for ERP menus
    Query params:
    - query: Search query
    - top_k: Number of results (default 5)
    """
    try:
        query = request.args.get('query', '').strip()
        top_k = int(request.args.get('top_k', 5))
        
        if not query:
            return jsonify({'error': 'Query is required'}), 400
        
        menus = menu_search.search_menus(query, top_k)
        
        return jsonify({
            'query': query,
            'results': menus,
            'count': len(menus)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@menu_bp.route('/api/menu/modules', methods=['GET'])
def get_modules():
    """
    Get all ERP modules
    """
    try:
        from database.db import db
        
        query = """
            SELECT DISTINCT module
            FROM erp_menus
            ORDER BY module
        """
        results = db.execute_query(query, fetch_all=True)
        
        modules = [row['module'] for row in results]
        
        return jsonify({
            'modules': modules
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@menu_bp.route('/api/menu/all', methods=['GET'])
def get_all_menus():
    """
    Get all ERP menus
    Query params:
    - module: Optional filter by module
    """
    try:
        from database.db import db
        
        module = request.args.get('module')
        
        if module:
            query = "SELECT * FROM erp_menus WHERE module = ? ORDER BY menu_name"
            results = db.execute_query(query, (module,), fetch_all=True)
        else:
            query = "SELECT * FROM erp_menus ORDER BY module, menu_name"
            results = db.execute_query(query, fetch_all=True)
        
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
        
        return jsonify({
            'menus': menus,
            'count': len(menus)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
