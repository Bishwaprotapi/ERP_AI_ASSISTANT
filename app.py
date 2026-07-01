"""
ERP AI Assistant - Main Flask Application
"""
from flask import Flask, render_template, send_from_directory
from flask_cors import CORS
from config import Config
import os

# Initialize Flask app
app = Flask(__name__,
            template_folder='dashboard/templates',
            static_folder='dashboard/static')

# Load configuration
app.config.from_object(Config)

# Enable CORS
CORS(app)

# Register API blueprints
from api.chat import chat_bp
from api.menu import menu_bp
from api.upload import upload_bp
from api.train import train_bp
from api.health import health_bp

app.register_blueprint(chat_bp)
app.register_blueprint(menu_bp)
app.register_blueprint(upload_bp)
app.register_blueprint(train_bp)
app.register_blueprint(health_bp)

# Routes
@app.route('/')
def index():
    """Serve the dashboard"""
    return render_template('index.html')

@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files"""
    return send_from_directory('dashboard/static', filename)

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return {'error': 'Not found'}, 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return {'error': 'Internal server error'}, 500

def initialize_database():
    """Initialize database with seed data"""
    from database.db import db
    from database.seed import seed_erp_menus
    
    # Seed ERP menus if database is empty
    query = "SELECT COUNT(*) as count FROM erp_menus"
    result = db.execute_query(query, fetch_one=True)
    
    if result and result['count'] == 0:
        print("Seeding ERP menus...")
        seed_erp_menus()

def initialize_vectorstore():
    """Initialize vector store from knowledge base"""
    from training.build_index import index_builder
    
    # Build index from knowledge base if it doesn't exist
    if not os.path.exists(Config.FAISS_INDEX_PATH):
        print("Building initial vector index from knowledge base...")
        index_builder.build_index_from_knowledge_base()

if __name__ == '__main__':
    # Initialize database
    initialize_database()
    
    # Initialize vector store
    initialize_vectorstore()
    
    # Run Flask app
    print(f"Starting ERP AI Assistant on {Config.HOST}:{Config.PORT}")
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
