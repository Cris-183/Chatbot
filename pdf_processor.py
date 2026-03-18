"""
PDF Processor Module
Handles extraction of text from PDF documents.
"""

import os
from pathlib import Path
from PyPDF2 import PdfReader


class PDFProcessor:
    """Processes PDF documents and extracts text content."""
    
    def __init__(self):
        """Initialize the PDF processor."""
        self.supported_formats = ['.pdf']
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """
        Extract text from a PDF file.
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Extracted text from the PDF
            
        Raises:
            FileNotFoundError: If the file doesn't exist
            ValueError: If the file is not a valid PDF
        """
        # Validate file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Validate file extension
        file_ext = Path(file_path).suffix.lower()
        if file_ext != '.pdf':
            raise ValueError(f"File must be a PDF. Got: {file_ext}")
        
        try:
            text = ""
            with open(file_path, 'rb') as pdf_file:
                pdf_reader = PdfReader(pdf_file)
                
                # Extract text from all pages
                for page_num, page in enumerate(pdf_reader.pages):
                    page_text = page.extract_text()
                    if page_text:
                        text += f"\n--- Page {page_num + 1} ---\n"
                        text += page_text
            
            if not text.strip():
                raise ValueError("No text found in PDF. PDF may be image-based or corrupted.")
            
            return text
        
        except Exception as e:
            raise ValueError(f"Error reading PDF: {str(e)}")
    
    def extract_metadata(self, file_path: str) -> dict:
        """
        Extract metadata from a PDF file.
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Dictionary containing PDF metadata
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        metadata = {}
        try:
            with open(file_path, 'rb') as pdf_file:
                pdf_reader = PdfReader(pdf_file)
                metadata['pages'] = len(pdf_reader.pages)
                
                if pdf_reader.metadata:
                    metadata['title'] = pdf_reader.metadata.get('/Title', 'Unknown')
                    metadata['author'] = pdf_reader.metadata.get('/Author', 'Unknown')
                    metadata['subject'] = pdf_reader.metadata.get('/Subject', 'Unknown')
        
        except Exception as e:
            print(f"Warning: Could not extract metadata: {str(e)}")
        
        return metadata
