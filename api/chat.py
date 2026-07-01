"""
Chat API endpoint
"""
from flask import Blueprint, request, jsonify
from chatbot.router import query_router
from chatbot.llm import llm_client
from chatbot.retriever import document_retriever
from chatbot.prompt_builder import prompt_builder
from chatbot.conversation import conversation_manager

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/api/chat', methods=['POST'])
def chat():
    """
    Main chat endpoint
    Expects JSON:
    {
        "message": "user message",
        "session_id": "optional session id",
        "language": "optional language code (en/bn)"
    }
    """
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        session_id = data.get('session_id')
        language = data.get('language', 'en')
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Detect language if not provided
        if not language or language not in ['en', 'bn']:
            language = query_router.detect_language(message)
        
        # Create new conversation if no session_id
        if not session_id:
            session_id = conversation_manager.create_conversation(language=language)
        
        # Store user message
        conversation_manager.add_message(session_id, 'user', message)
        
        # Route query
        query_type = query_router.route_query(message)
        
        # Retrieve context if ERP query
        context = None
        if query_type == 'erp':
            context = document_retriever.retrieve_context(message, query_type)
        
        # Build prompt
        if query_type == 'erp':
            system_prompt = prompt_builder.build_erp_prompt(message, context, language)
        else:
            system_prompt = prompt_builder.build_general_prompt(message, language)
        
        # Generate response
        response = llm_client.generate(message, system_prompt)
        
        # Store assistant message
        conversation_manager.add_message(session_id, 'assistant', response)
        
        return jsonify({
            'response': response,
            'session_id': session_id,
            'query_type': query_type,
            'language': language
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chat_bp.route('/api/chat/history', methods=['GET'])
def get_history():
    """
    Get conversation history
    Query params:
    - session_id: Session ID
    - limit: Maximum number of messages (default 10)
    """
    try:
        session_id = request.args.get('session_id')
        limit = int(request.args.get('limit', 10))
        
        if not session_id:
            return jsonify({'error': 'Session ID is required'}), 400
        
        history = conversation_manager.get_conversation_history(session_id, limit)
        
        return jsonify({
            'session_id': session_id,
            'history': history
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chat_bp.route('/api/chat/conversations', methods=['GET'])
def get_conversations():
    """
    Get all conversations
    Query params:
    - user_id: Optional user ID
    - limit: Maximum number of conversations (default 20)
    """
    try:
        user_id = request.args.get('user_id')
        limit = int(request.args.get('limit', 20))
        
        conversations = conversation_manager.get_all_conversations(user_id, limit)
        
        return jsonify({
            'conversations': conversations
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chat_bp.route('/api/chat/new', methods=['POST'])
def new_conversation():
    """
    Create a new conversation
    Expects JSON:
    {
        "user_id": "optional user id",
        "language": "optional language code (en/bn)"
    }
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        language = data.get('language', 'en')
        
        session_id = conversation_manager.create_conversation(user_id, language)
        
        return jsonify({
            'session_id': session_id,
            'language': language
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
