from pydantic import BaseModel
from typing import Dict, List, Any, Optional
from enum import Enum

class FileType(str, Enum):
    PDF = "pdf"
    DOCX = "docx"
    IMAGE = "image"

class DocumentRequest(BaseModel):
    fileName: str
    fileType: FileType
    fileBase64: str

class Entities(BaseModel):
    names: List[str] = []
    dates: List[str] = []
    organizations: List[str] = []
    amounts: List[str] = []

class AnalysisResponse(BaseModel):
    status: str
    fileName: str
    summary: str
    entities: Entities
    sentiment: str

class ErrorResponse(BaseModel):
    status: str = "error"
    message: str