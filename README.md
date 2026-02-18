Cortexa AI

Cortexa is an AI-powered Chrome Extension that helps you learn smarter from any webpage.

It allows you to:

Ask questions about any webpage

Highlight important content

Generate structured notes

Export notes as a PDF




✨ Features
🔍 Context-Aware Q&A (RAG)

Ask questions based on the current webpage

Uses semantic search with embeddings

Provides structured answers:

Explanation

Key Points

Examples




📝 Smart Notes Generation

Highlight any text on a webpage

Generate:

Detailed explanations

Key points

Interview-style Q&A





📄 PDF Export

Convert generated notes into clean PDFs

One-click download





💾 Persistent Notes

Notes saved across pages using Chrome storage





🛠️ Tech Stack
🌐 Frontend (Chrome Extension)

HTML, CSS

JavaScript

Chrome APIs (storage, scripting)




⚙️ Backend (FastAPI)

FastAPI

LangChain

Gemini API (Google Generative AI)

ChromaDB (Vector Store)

HuggingFace Embeddings





📄 PDF Generation

ReportLab

⚙️ Setup Instructions
1. Clone the repo
git clone https://github.com/worldofchaitanya1/Cortexa-AI.git
cd Cortexa-AI

2. Backend Setup
cd cortexa-backend

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt


Create a .env file:

GOOGLE_API_KEY=your_gemini_api_key




Run the server:

uvicorn main:app --reload

3. Load Chrome Extension

Go to: chrome://extensions/

Enable Developer Mode

Click Load unpacked

Select cortexa-extension/




🧪 How to Use

Open any webpage

Click the Cortexa extension

Click Load

Ask questions

Highlight text inside extension

Click Add to notes

Generate notes

Export as PDF




🚀 Notes

Make sure your backend is running before using the extension

Ensure your Gemini API key is valid