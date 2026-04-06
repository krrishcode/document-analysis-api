import base64
import io
from PyPDF2 import PdfReader
from docx import Document
from PIL import Image
import pytesseract
from typing import List, Dict, Any
import cv2
import numpy as np

class DocumentProcessor:
    @staticmethod
    def decode_base64(file_base64: str) -> bytes:
        """Decode base64 string to bytes"""
        return base64.b64decode(file_base64)
    
    @staticmethod
    def extract_pdf_text(file_bytes: bytes) -> str:
        """Extract text from PDF"""
        try:
            pdf_reader = PdfReader(io.BytesIO(file_bytes))
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            raise Exception(f"PDF extraction failed: {str(e)}")
    
    @staticmethod
    def extract_docx_text(file_bytes: bytes) -> str:
        """Extract text from DOCX"""
        try:
            doc = Document(io.BytesIO(file_bytes))
            text = []
            for para in doc.paragraphs:
                text.append(para.text)
            return "\n".join(text).strip()
        except Exception as e:
            raise Exception(f"DOCX extraction failed: {str(e)}")
    
    @staticmethod
    def extract_image_text(file_bytes: bytes) -> str:
        """Extract text from image using OCR"""
        try:
            # Convert bytes to image
            image = Image.open(io.BytesIO(file_bytes))
            
            # Convert PIL to OpenCV format
            opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
            # Preprocess image for better OCR
            gray = cv2.cvtColor(opencv_image, cv2.COLOR_BGR2GRAY)
            gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
            
            # Extract text using Tesseract
            custom_config = r'--oem 3 --psm 6'
            text = pytesseract.image_to_string(gray, config=custom_config)
            return text.strip()
        except Exception as e:
            raise Exception(f"Image OCR failed: {str(e)}")
    
    @staticmethod
    def process_document(file_type: str, file_base64: str) -> str:
        """Process documen t based on type"""
        file_bytes = DocumentProcessor.decode_base64(file_base64)
        
        if file_type == "pdf":
            return DocumentProcessor.extract_pdf_text(file_bytes)
        elif file_type == "docx":
            return DocumentProcessor.extract_docx_text(file_bytes)
        elif file_type == "image":
            return DocumentProcessor.extract_image_text(file_bytes)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")