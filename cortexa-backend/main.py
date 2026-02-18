from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from rag import ingest_tabs
from rag import query_rag
from notes_generator import generate_notes
from notes_generator import model  # Gemini model
from fastapi.responses import FileResponse
from pdf_generator import create_pdf


app = FastAPI()

# ------------------------
# Models
# ------------------------


class Tab(BaseModel):
    text: str
    url: str


class IngestRequest(BaseModel):
    tabs: List[Tab]


class QueryRequest(BaseModel):
    query: str


class Note(BaseModel):
    text: str
    label: str


class GenerateNotesRequest(BaseModel):
    notes: List[Note]
    include_summary: bool = True
    include_keypoints: bool = True
    include_qa: bool = True


# ------------------------
# Routes
# ------------------------


@app.get("/")
def root():
    return {"message": "Cortexa backend running"}


# ------------------------
# 1. INGEST
# ------------------------


@app.post("/ingest")
def ingest_data(request: IngestRequest):
    ingest_tabs(request.tabs)

    return {
        "status": "success",
        "message": "Tabs processed and stored",
    }


# ------------------------
# 2. QUERY
# ------------------------


@app.post("/query")
def query_data(request: QueryRequest):

    # Step 1: Retrieve relevant chunks
    results = query_rag(request.query)

    # Step 2: Combine into context
    context = "\n".join(results)

    # Step 3: Create prompt
    prompt = f"""
    You are an AI learning assistant.

    Use the context below to answer the question.

    If the context is helpful, use it.
    You may expand slightly for better understanding.

    Context:
    {context}

    Question:
    {request.query}

    Answer in a detailed and structured way:

    1. Explanation:
    - Write 5–8 lines explaining the concept clearly
    - Explain what it is, how it works, and why it is important

    2. Key Points:
    - Give 3–5 important points (short and clear)

    3. Example (if possible):
    - Give a simple real-world example

    Keep it easy to understand and informative.
    Avoid very short answers.

    Do NOT use markdown symbols like *, **, or numbers.
    Use clean plain text.
    """

    # Step 4: Call LLM
    try:
        response = model.invoke(prompt)
        return {"answer": response.content}
    except Exception as e:
        return {"answer": "Gemini API Problem. Try again later."}


# ------------------------
# 3. GENERATE NOTES
# ------------------------


@app.post("/generate-notes")
def generate_notes_api(request: GenerateNotesRequest):

    result = generate_notes(
        notes=[note.model_dump() for note in request.notes],
        include_summary=request.include_summary,
        include_keypoints=request.include_keypoints,
        include_qa=request.include_qa,
    )

    return {"output": result}


# ------------------------
# 3. GENERATE PDF
# ------------------------


@app.post("/generate-pdf")
def generate_pdf(request: GenerateNotesRequest):

    # Step 1: Generate notes using existing function
    result = generate_notes(
        notes=[note.model_dump() for note in request.notes],
        include_summary=request.include_summary,
        include_keypoints=request.include_keypoints,
        include_qa=request.include_qa,
    )

    # Step 2: Create PDF
    file_path = create_pdf(result)

    return FileResponse(
        file_path, media_type="application/pdf", filename="Cortexa_Notes.pdf"
    )
