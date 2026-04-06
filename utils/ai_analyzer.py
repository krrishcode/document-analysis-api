import google.generativeai as genai
import nltk
import re
from typing import Dict, List
import spacy
from dotenv import load_dotenv
import os

load_dotenv()

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')

# Load spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    import subprocess
    subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm")

class AIAnalyzer:
    def __init__(self):
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        # Initializing Gemini model requested by the user
        self.model = genai.GenerativeModel('gemini-3.1-flash-lite-preview')
    
    def extract_entities_spacy(self, text: str) -> Dict[str, List[str]]:
        """Extract entities using spaCy NER"""
        doc = nlp(text)
        entities = {
            "names": [],
            "dates": [],
            "organizations": [],
            "amounts": []
        }
        
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                entities["names"].append(ent.text)
            elif ent.label_ == "DATE":
                entities["dates"].append(ent.text)
            elif ent.label_ == "ORG":
                entities["organizations"].append(ent.text)
            elif ent.label_ == "MONEY":
                entities["amounts"].append(ent.text)
        
        # Additional regex patterns for amounts and dates
        amounts_pattern = r'[₹$]\d+(?:,\d{3})*(?:\.\d{2})?'
        entities["amounts"].extend(re.findall(amounts_pattern, text))
        
        date_pattern = r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}'
        entities["dates"].extend(re.findall(date_pattern, text))
        
        # Remove duplicates
        for key in entities:
            entities[key] = list(set(entities[key]))
        
        return entities
    
    def generate_summary(self, text: str) -> str:
        """Generate summary using Gemini"""
        try:
            prompt = f"""
            Please provide a concise 1-2 sentence summary of the following document content:
            
            "{text[:2000]}"
            
            Focus on key information like purpose, main entities, dates, and amounts.
            """
            
            response = self.model.generate_content(prompt)
            # Make sure response has text
            if response and response.text:
                return response.text.strip()
            return "No summary generated from AI response."
        except Exception as e:
            # Fallback summary
            print(f"Gemini API error: {e}")
            sentences = nltk.sent_tokenize(text)
            return " ".join(sentences[:3]) if sentences else "Unable to generate summary"
    
    def analyze_sentiment(self, text: str) -> str:
        """Analyze sentiment using keyword-based approach"""
        positive_words = [
            'good', 'excellent', 'great', 'success', 'happy', 'pleased',
            'wonderful', 'fantastic', 'outstanding', 'positive', 'benefit',
            'profit', 'growth', 'improve', 'best', 'award', 'achievement'
        ]
        negative_words = [
            'bad', 'poor', 'failure', 'sad', 'issue', 'problem', 'risk',
            'loss', 'decline', 'worst', 'complaint', 'damage', 'penalty',
            'debt', 'lawsuit', 'violation', 'terminate', 'reject'
        ]
        
        text_lower = text.lower()
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        
        if pos_count > neg_count:
            return "Positive"
        elif neg_count > pos_count:
            return "Negative"
        else:
            return "Neutral"
    
    def analyze_document(self, text: str) -> Dict:
        """Complete document analysis"""
        entities = self.extract_entities_spacy(text)
        summary = self.generate_summary(text)
        sentiment = self.analyze_sentiment(text)
        
        return {
            "summary": summary,
            "entities": entities,
            "sentiment": sentiment
        }