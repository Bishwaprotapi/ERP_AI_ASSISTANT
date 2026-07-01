"""
Chunk documents for processing
"""
from config import Config
import os
from PyPDF2 import PdfReader
from docx import Document

class DocumentChunker:
    def __init__(self):
        self.chunk_size = Config.CHUNK_SIZE
        self.chunk_overlap = Config.CHUNK_OVERLAP
    
    def chunk_text(self, text):
        """
        Split text into chunks
        Args:
            text: Input text
        Returns:
            List of text chunks
        """
        chunks = []
        words = text.split()
        
        for i in range(0, len(words), self.chunk_size - self.chunk_overlap):
            chunk = ' '.join(words[i:i + self.chunk_size])
            if chunk.strip():
                chunks.append(chunk)
        
        return chunks
    
    def chunk_pdf(self, file_path):
        """
        Extract and chunk PDF content
        Args:
            file_path: Path to PDF file
        Returns:
            List of text chunks
        """
        try:
            reader = PdfReader(file_path)
            text = ""
            
            for page in reader.pages:
                text += page.extract_text() + "\n"
            
            return self.chunk_text(text)
        
        except Exception as e:
            print(f"Error chunking PDF: {e}")
            return []
    
    def chunk_docx(self, file_path):
        """
        Extract and chunk DOCX content
        Args:
            file_path: Path to DOCX file
        Returns:
            List of text chunks
        """
        try:
            doc = Document(file_path)
            text = ""
            
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            
            return self.chunk_text(text)
        
        except Exception as e:
            print(f"Error chunking DOCX: {e}")
            return []
    
    def chunk_txt(self, file_path):
        """
        Extract and chunk TXT content
        Args:
            file_path: Path to TXT file
        Returns:
            List of text chunks
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            
            return self.chunk_text(text)
        
        except Exception as e:
            print(f"Error chunking TXT: {e}")
            return []
    
    def chunk_document(self, file_path, file_type):
        """
        Chunk document based on file type
        Args:
            file_path: Path to file
            file_type: File extension
        Returns:
            List of text chunks
        """
        file_type = file_type.lower()
        
        if file_type == 'pdf':
            return self.chunk_pdf(file_path)
        elif file_type in ['docx', 'doc']:
            return self.chunk_docx(file_path)
        elif file_type == 'txt':
            return self.chunk_txt(file_path)
        else:
            print(f"Unsupported file type: {file_type}")
            return []

# Global chunker instance
document_chunker = DocumentChunker()
