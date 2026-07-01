# ERP AI Assistant

A hybrid RAG + General AI assistant for ERP systems that can help users find menus, answer questions from SOPs/manuals, provide training assistance, and handle general knowledge queries in both English and Bangla.

## Developer

**Bishwaprotap Ray**
- **Role**: Software Developer Intern | AI & Machine Learning Engineer
- **Education**: B.Sc. in Computer Science & Engineering (International University of Business Agriculture and Technology)
- **Specialization**: AI, Machine Learning, LLM, FastAPI, Voice Assistant Development, RAG Systems, NLP
- **Location**: Dhaka, Bangladesh
- **Mobile**: +8801788974534
- **Email**: baburay214@gmail.com
- **LinkedIn**: [linkedin.com/in/bishwaprotap-ray](https://www.linkedin.com/in/bishwaprotap-ray/)
- **GitHub**: [github.com/Bishwaprotapi](https://github.com/Bishwaprotapi)

## Features

- **ERP Menu Search**: Find ERP menus and navigation paths
- **Document Q&A**: Answer questions from SOPs, manuals, and training materials
- **Training Assistant**: Help with ERP system training
- **General AI**: Handle general knowledge and programming questions
- **Bilingual Support**: Support for both English and Bangla
- **API Integration**: RESTful API for integration with main ERP system
- **Web Dashboard**: Modern web interface for interaction

## Architecture

```
┌────────────────────┐
│ Main ERP System    │
└──────────┬─────────┘
           │ API Call
           ▼

┌────────────────────┐
│ Flask API Server   │
└──────────┬─────────┘
           │
           ▼

┌────────────────────┐
│ Query Router       │
└──────────┬─────────┘
           │
     ┌─────┴──────┐
     │            │
     ▼            ▼

 ERP Query    General Query

     │            │
     ▼            ▼

SQLite KB      Qwen2.5

     │
     ▼

FAISS Search

     │
     ▼

Qwen2.5

     │
     ▼

Response
```

## Technologies

- **Backend**: Python 3.11, Flask
- **AI**: KoboldCpp, Qwen2.5 7B Instruct
- **RAG**: FAISS, Sentence Transformers
- **Database**: SQLite3
- **Frontend**: HTML, CSS, JavaScript
- **Document Processing**: PyPDF, python-docx

## Installation

### Prerequisites

- Python 3.11 or higher
- KoboldCpp with Qwen2.5 7B Instruct model
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd ERP_AI_ASSISTANT
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
Edit `.env` file and set your configuration:
```env
SECRET_KEY=your-secret-key
DEBUG=True
HOST=0.0.0.0
PORT=5000

# LLM Configuration
LLM_API_URL=http://localhost:5001/api/extra/generate
LLM_MODEL=Qwen/Qwen2.5-7B-Instruct
LLM_MAX_TOKENS=2048
LLM_TEMPERATURE=0.7
```

4. Start KoboldCpp with Qwen2.5 model:
```bash
koboldcpp.exe --model Qwen2.5-7B-Instruct.gguf --port 5001
```

5. Initialize the database:
```bash
python database/seed.py
```

6. Build the initial vector index:
```bash
python training/build_index.py
```

7. Run the application:
```bash
python app.py
```

8. Access the dashboard:
Open your browser and navigate to `http://localhost:5000`

## Project Structure

```
ERP_AI_ASSISTANT/
│
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
├── README.md                   # This file
│
├── api/                        # API endpoints
│   ├── chat.py                # Chat API
│   ├── train.py               # Training API
│   ├── upload.py              # Document upload API
│   ├── menu.py                # Menu search API
│   └── health.py              # Health check API
│
├── chatbot/                    # Chatbot core modules
│   ├── llm.py                 # LLM client
│   ├── rag.py                 # RAG system
│   ├── retriever.py           # Document retriever
│   ├── router.py              # Query router
│   ├── prompt_builder.py      # Prompt builder
│   ├── embeddings.py          # Embedding generator
│   ├── menu_search.py         # Menu search
│   └── conversation.py        # Conversation management
│
├── database/                   # Database files
│   ├── ai.db                  # SQLite database
│   ├── schema.sql             # Database schema
│   ├── db.py                  # Database client
│   └── seed.py                # Database seeding
│
├── knowledge_base/             # Knowledge base JSON files
│   ├── procurement.json
│   ├── hr.json
│   ├── finance.json
│   ├── inventory.json
│   ├── sales.json
│   ├── logistics.json
│   ├── shipping.json
│   ├── manufacturing.json
│   └── transport.json
│
├── vectorstore/                # FAISS vector store
│   ├── faiss_index.bin
│   └── metadata.pkl
│
├── documents/                  # Document storage
│   ├── SOP/
│   ├── Manuals/
│   ├── Training/
│   └── Policies/
│
├── uploads/                    # Uploaded files
│
├── training/                   # Training scripts
│   ├── build_index.py         # Build FAISS index
│   ├── sync_documents.py      # Sync documents to database
│   ├── chunk_documents.py     # Chunk documents
│   └── create_embeddings.py   # Create embeddings
│
├── dashboard/                  # Web dashboard
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       ├── js/
│       │   └── app.js
│       └── images/
│
├── logs/                       # Application logs
└── tests/                      # Test files
```

## API Endpoints

### Chat API

- `POST /api/chat` - Send a message to the AI assistant
- `GET /api/chat/history?session_id=<id>&limit=<n>` - Get conversation history
- `GET /api/chat/conversations?user_id=<id>&limit=<n>` - Get all conversations
- `POST /api/chat/new` - Create a new conversation

### Menu API

- `GET /api/menu/search?query=<text>&top_k=<n>` - Search ERP menus
- `GET /api/menu/modules` - Get all ERP modules
- `GET /api/menu/all?module=<name>` - Get all menus (optional module filter)

### Upload API

- `POST /api/upload` - Upload a document
- `GET /api/upload/documents?category=<name>&processed=<bool>` - Get uploaded documents

### Training API

- `GET /api/train/status?task_type=<type>` - Get training status
- `POST /api/train/start` - Start a training task
- `POST /api/train/update` - Update training status (internal)

### Health API

- `GET /api/health` - System health check
- `GET /api/health/llm` - LLM service health check

## Usage

### Using the Web Dashboard

1. Open the dashboard in your browser
2. Start chatting with the AI assistant
3. Upload documents in the Upload section
4. Monitor training status in the Training section
5. Check system health in the Health section

### Using the API

Example chat request:
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "How do I create a purchase order?",
    "language": "en"
  }'
```

Example menu search:
```bash
curl "http://localhost:5000/api/menu/search?query=purchase%20order&top_k=5"
```

## Document Processing

### Adding Documents

1. Place documents in the appropriate folder:
   - SOPs → `documents/SOP/`
   - Manuals → `documents/Manuals/`
   - Training materials → `documents/Training/`
   - Policies → `documents/Policies/`

2. Sync documents to database:
```bash
python training/sync_documents.py
```

3. Create embeddings:
```bash
python training/create_embeddings.py
```

4. Rebuild index:
```bash
python training/build_index.py
```

### Supported Formats

- PDF (.pdf)
- Word Document (.docx, .doc)
- Text File (.txt)

## Configuration

Key configuration options in `config.py`:

- `LLM_API_URL`: URL for KoboldCpp API
- `LLM_MODEL`: Model name
- `EMBEDDING_MODEL`: Sentence transformer model
- `CHUNK_SIZE`: Document chunk size (default: 500)
- `TOP_K_RESULTS`: Number of RAG results (default: 3)
- `MAX_CONTEXT_LENGTH`: Maximum conversation history (default: 10)

## Troubleshooting

### LLM Connection Issues

- Ensure KoboldCpp is running on the configured port
- Check the LLM_API_URL in .env file
- Verify the model is loaded correctly

### Database Issues

- Delete `database/ai.db` and run `database/seed.py` to recreate
- Check file permissions on database directory

### Vector Store Issues

- Delete `vectorstore/` directory and run `training/build_index.py`
- Ensure sufficient disk space for embeddings

## Development

### Running in Debug Mode

Set `DEBUG=True` in `.env` file for development mode with auto-reload.

### Adding New Knowledge Base Entries

Add entries to the appropriate JSON file in `knowledge_base/`:
```json
[
    {
        "title": "Topic Title",
        "content": "Detailed content here",
        "keywords": "keyword1, keyword2, keyword3"
    }
]
```

Then rebuild the index:
```bash
python training/build_index.py
```

## License

[Your License Here]

## Support

For issues and questions, please contact [Your Contact Information].
