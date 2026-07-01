"""
Document upload API endpoint
"""
from flask import Blueprint, request, jsonify
import os
from werkzeug.utils import secure_filename
from config import Config
from database.db import db

upload_bp = Blueprint('upload', __name__)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

@upload_bp.route('/api/upload', methods=['POST'])
def upload_document():
    """
    Upload a document
    Expects multipart/form-data:
    - file: Document file
    - category: Document category (SOP, Manual, Training, Policy)
    """
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        category = request.form.get('category', 'Other')
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed'}), 400
        
        # Secure filename
        filename = secure_filename(file.filename)
        
        # Create unique filename
        timestamp = str(int(datetime.now().timestamp()))
        unique_filename = f"{timestamp}_{filename}"
        
        # Save file
        file_path = os.path.join(Config.UPLOADS_PATH, unique_filename)
        file.save(file_path)
        
        # Store in database
        file_ext = filename.rsplit('.', 1)[1].lower()
        query = """
            INSERT INTO documents (filename, file_path, file_type, category)
            VALUES (?, ?, ?, ?)
        """
        doc_id = db.execute_query(query, (filename, file_path, file_ext, category))
        
        return jsonify({
            'message': 'File uploaded successfully',
            'document_id': doc_id,
            'filename': filename,
            'category': category
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@upload_bp.route('/api/upload/documents', methods=['GET'])
def get_documents():
    """
    Get all uploaded documents
    Query params:
    - category: Optional filter by category
    - processed: Optional filter by processed status
    """
    try:
        category = request.args.get('category')
        processed = request.args.get('processed')
        
        query = "SELECT * FROM documents"
        params = []
        conditions = []
        
        if category:
            conditions.append("category = ?")
            params.append(category)
        
        if processed is not None:
            conditions.append("processed = ?")
            params.append(processed.lower() == 'true')
        
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        
        query += " ORDER BY uploaded_at DESC"
        
        results = db.execute_query(query, tuple(params) if params else None, fetch_all=True)
        
        documents = []
        for row in results:
            documents.append({
                'id': row['id'],
                'filename': row['filename'],
                'file_type': row['file_type'],
                'category': row['category'],
                'uploaded_at': row['uploaded_at'],
                'processed': bool(row['processed']),
                'chunk_count': row['chunk_count']
            })
        
        return jsonify({
            'documents': documents,
            'count': len(documents)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
