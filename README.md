# AI-Powered Document Analysis API 🚀

## Description
Intelligent document processing REST API that extracts, analyzes, and summarizes content from PDF, DOCX, and images using OCR + AI. 
This project uses **Google Gemini** for intelligent AI analysis!

## Tech Stack
- **Framework**: FastAPI (Python)
- **Document Processing**: PyPDF2, python-docx, Tesseract OCR, OpenCV
- **AI/ML**: Google Gemini (google-generativeai), spaCy NER, NLTK
- **Deployment**: Uvicorn

## Required Prerequisites
Before running this API, ensure your system has installed:
1. **Python 3.10+**
2. **Tesseract OCR Engine**
     - Windows: Download from UB-Mannheim's Github and make sure the executable directory is added to your computer's `PATH`.
     - Linux (Ubuntu): `sudo apt install tesseract-ocr`
     - Mac: `brew install tesseract`

---

## 💻 Setup Instructions for a New Device

### 1. Clone the repository
```bash
git clone https://github.com/krrishcode/document-analysis-api.git
cd document-analysis-api
```

### 2. Set up the Virtual Environment
Create an isolated Python environment and activate it:
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Language Models (SpaCy & NLTK)
Run the following script to download required NLTK tokenizers and the spaCy natural language processing model:
```bash
python -m spacy download en_core_web_sm
```

### 5. Setup Environment Variables
Create a file named `.env` in the root of your project directory and add the following keys:
```env
API_KEY=sk_track2_987654321
GEMINI_API_KEY=your_gemini_api_key_here
```
*(Optionally copy the provided template: `cp .env.example.env .env`)*

---

## 🚀 Running the Server

Start the FastAPI application using uvicorn:
```bash
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

The server is now running! 
- **View Interactive API UI (Swagger):** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Check Server Health:** [http://localhost:8000/health](http://localhost:8000/health)

## Example API Usage (Test Client)
You can test the application programmatically by running the included `test_client.py` file which analyzes the sample word document:
```bash
python test_client.py
```