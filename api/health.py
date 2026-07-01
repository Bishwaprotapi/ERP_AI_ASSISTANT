"""
Health check API endpoint
"""
from flask import Blueprint, jsonify
import os
from config import Config

health_bp = Blueprint('health', __name__)

@health_bp.route('/api/health', methods=['GET'])
def health_check():
    """
    Health check endpoint
    Returns system status
    """
    try:
        # Check database
        db_exists = os.path.exists(Config.DATABASE_PATH)
        
        # Check vector store
        vectorstore_exists = os.path.exists(Config.FAISS_INDEX_PATH)
        
        # Check knowledge base
        kb_exists = os.path.exists(Config.KNOWLEDGE_BASE_PATH)
        
        # Check uploads directory
        uploads_exists = os.path.exists(Config.UPLOADS_PATH)
        
        status = {
            'status': 'healthy' if all([db_exists, uploads_exists]) else 'unhealthy',
            'components': {
                'database': 'ok' if db_exists else 'missing',
                'vectorstore': 'ok' if vectorstore_exists else 'missing',
                'knowledge_base': 'ok' if kb_exists else 'missing',
                'uploads': 'ok' if uploads_exists else 'missing'
            }
        }
        
        return jsonify(status)
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500

@health_bp.route('/api/health/llm', methods=['GET'])
def llm_health():
    """
    Check LLM service availability
    """
    try:
        import requests
        response = requests.get(Config.LLM_API_URL.replace('/api/extra/generate', ''), timeout=5)
        
        return jsonify({
            'status': 'ok' if response.status_code == 200 else 'error',
            'llm_url': Config.LLM_API_URL
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500
