# ReviewSense

AI-powered review analysis system.

## Features
- Sentiment analysis (DistilBERT)
- Review summarization (BART)
- Keyword extraction
- Batch processing
- FastAPI backend

## API

POST /analyze
```json
{
  "reviews": ["Great product", "Terrible delivery"]
}

{
  "sentiment": [...],
  "summary": "...",
  "keywords": ["product", "delivery"]
}

---

## 3. Folder cleanup (THIS MATTERS)

Final structure:
backend/
├── main.py
├── model.py
├── service/
│ ├── sentiment.py
│ ├── summerization.py
│ ├── keywords.py
│ └── analysis.py
├── requirements.txt
└── README.md


---

## 4. requirements.txt (clean & minimal)

```txt
fastapi
uvicorn
transformers
torch
nltk
pydantic
