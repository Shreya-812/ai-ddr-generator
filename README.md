# AI-Based Detailed Diagnostic Report (DDR) Generator

This project is an AI-powered system that analyzes building inspection
and thermal imaging reports to generate a structured
Detailed Diagnostic Report (DDR).

## Features

- PDF text extraction
- OCR-based thermal data analysis
- Temperature statistics generation
- Evidence-based reasoning using Gemini LLM
- Bullet-style professional DDR output
- Missing and conflict detection

## Tech Stack

- Python 3
- Google Gemini API
- pdfplumber
- pytesseract
- Pillow
- dotenv


## Setup

1. Clone repository
2. Create virtual environment
3. Install dependencies

```bash
pip install -r requirements.txt

#add .env
GEMINI_API_KEY=your_api_key_here

#Run
python main.py
```
## Output

Generated DDR will be saved in:

output/ddr_report.txt

## Author

Shreya Singh

