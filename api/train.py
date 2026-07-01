"""
Training API endpoint
"""
from flask import Blueprint, request, jsonify
from database.db import db

train_bp = Blueprint('train', __name__)

@train_bp.route('/api/train/status', methods=['GET'])
def get_training_status():
    """
    Get training status
    Query params:
    - task_type: Optional filter by task type
    """
    try:
        task_type = request.args.get('task_type')
        
        query = "SELECT * FROM training_status"
        params = []
        
        if task_type:
            query += " WHERE task_type = ?"
            params.append(task_type)
        
        query += " ORDER BY started_at DESC LIMIT 10"
        
        results = db.execute_query(query, tuple(params) if params else None, fetch_all=True)
        
        statuses = []
        for row in results:
            statuses.append({
                'id': row['id'],
                'task_type': row['task_type'],
                'status': row['status'],
                'progress': row['progress'],
                'total': row['total'],
                'error_message': row['error_message'],
                'started_at': row['started_at'],
                'completed_at': row['completed_at']
            })
        
        return jsonify({
            'statuses': statuses
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@train_bp.route('/api/train/start', methods=['POST'])
def start_training():
    """
    Start a training task
    Expects JSON:
    {
        "task_type": "index_build|document_sync|embedding_create"
    }
    """
    try:
        data = request.get_json()
        task_type = data.get('task_type')
        
        if not task_type:
            return jsonify({'error': 'Task type is required'}), 400
        
        if task_type not in ['index_build', 'document_sync', 'embedding_create']:
            return jsonify({'error': 'Invalid task type'}), 400
        
        # Create training status entry
        query = """
            INSERT INTO training_status (task_type, status, progress, total)
            VALUES (?, 'pending', 0, 0)
        """
        task_id = db.execute_query(query, (task_type,))
        
        return jsonify({
            'message': 'Training task created',
            'task_id': task_id,
            'task_type': task_type
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@train_bp.route('/api/train/update', methods=['POST'])
def update_training_status():
    """
    Update training status (internal use)
    Expects JSON:
    {
        "task_id": task ID,
        "status": "pending|running|completed|failed",
        "progress": current progress,
        "total": total items,
        "error_message": optional error message
    }
    """
    try:
        data = request.get_json()
        task_id = data.get('task_id')
        status = data.get('status')
        progress = data.get('progress', 0)
        total = data.get('total', 0)
        error_message = data.get('error_message')
        
        if not task_id or not status:
            return jsonify({'error': 'Task ID and status are required'}), 400
        
        query = """
            UPDATE training_status
            SET status = ?, progress = ?, total = ?, error_message = ?
        """
        params = [status, progress, total]
        
        if error_message:
            params.append(error_message)
        else:
            params.append(None)
        
        if status == 'completed':
            query += ", completed_at = CURRENT_TIMESTAMP"
        
        query += " WHERE id = ?"
        params.append(task_id)
        
        db.execute_query(query, tuple(params))
        
        return jsonify({
            'message': 'Training status updated'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
