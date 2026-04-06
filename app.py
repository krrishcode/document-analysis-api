from fastapi import FastAPI, HTTPException, Depends, Header, status
from fastapi.middleware.cors import CORSMiddleware
from models.schemas import (
    DocumentRequest, 
    AnalysisResponse, 
    ErrorResponse, 
    FileType
)
from utils.document_processor import DocumentProcessor
from utils.ai_analyzer import AIAnalyzer
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Document Analysis API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Key validation
API_KEY = os.getenv("API_KEY", "sk_track2_987654321")

def verify_api_key(x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    return x_api_key

analyzer = AIAnalyzer()
processor = DocumentProcessor()

@app.post("/api/document-analyze", response_model=AnalysisResponse)
async def analyze_document(
    request: DocumentRequest,
    api_key: str = Depends(verify_api_key)
):
    try:
        # Extract text from document
        text = processor.process_document(request.fileType, request.fileBase64)
        
        if not text.strip():
            raise HTTPException(status_code=400, detail="No text extracted from document")
        
        # Analyze with AI
        analysis = analyzer.analyze_document(text)
        
        return AnalysisResponse(
            status="success",
            fileName=request.fileName,
            **analysis
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)