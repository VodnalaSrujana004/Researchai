from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os
from openalex import search_similar_papers
from pdf_parser import extract_text
from gemini import ask_gemini
from compare import extract_pdf

app = FastAPI(title="Research Paper Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

paper_text = ""


@app.get("/")
def home():
    return {"message": "Research Paper Assistant API Running"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global paper_text

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    paper_text = extract_text(file_path)

    return {
        "message": "PDF uploaded successfully"
    }


@app.post("/summary")
def generate_summary():
    global paper_text

    if not paper_text:
        return {"error": "Please upload a PDF first."}

    prompt = f"""
You are a research assistant.

Analyze the following research paper.

Return ONLY JSON in this format:

{{
"summary":"",
"contributions":"",
"limitations":"",
"future_work":""
}}

Paper:

{paper_text}
"""

    response = ask_gemini(prompt)

    try:
        import json

        cleaned = response.replace("```json", "").replace("```", "").strip()

        return json.loads(cleaned)

    except Exception:
        return {
            "summary": response,
            "contributions": "",
            "limitations": "",
            "future_work": ""
        }

@app.post("/similar")
def similar():
    global paper_text

    if not paper_text:
        return {
            "topic": "",
            "papers": []
        }

    prompt = f"""
Read this research paper.

Return ONLY the main research topic.

Example:
Vision Transformers

Only return the topic.

Paper:

{paper_text}
"""

    topic = ask_gemini(prompt).strip()

    papers = search_similar_papers(topic)

    return {
        "topic": topic,
        "papers": papers
    }
    
    
@app.post("/compare")
async def compare(
    paper1: UploadFile = File(...),
    paper2: UploadFile = File(...)
):

    path1 = f"uploads/{paper1.filename}"
    path2 = f"uploads/{paper2.filename}"

    with open(path1, "wb") as f:
        f.write(await paper1.read())

    with open(path2, "wb") as f:
        f.write(await paper2.read())

    text1 = extract_pdf(path1)
    text2 = extract_pdf(path2)

    prompt = f"""
Compare these research papers.

Return ONLY markdown table.

Columns:

Category

Paper A

Paper B

Rows

Objective

Methodology

Dataset

Model

Results

Advantages

Limitations

Future Work

Paper A

{text1}

Paper B

{text2}
"""

    answer = ask_gemini(prompt)

    return {
        "comparison": answer
    }
    
@app.post("/citation")
def citation():

    global paper_text

    if not paper_text:
        return {"error":"Upload paper first"}

    prompt = f"""
Analyze this research paper.

Extract title, authors, year.

Generate citations in

APA

IEEE

MLA

BibTeX

Return ONLY JSON

{{
"apa":"",
"ieee":"",
"mla":"",
"bibtex":""
}}

Paper:

{paper_text}
"""

    response = ask_gemini(prompt)

    import json

    cleaned = (
        response
        .replace("```json","")
        .replace("```","")
        .strip()
    )

    return json.loads(cleaned)
    
@app.post("/insights")
def insights():

    global paper_text

    if not paper_text:
        return {"error":"Upload a paper first"}

    prompt = f"""
Analyze this research paper.

Return ONLY valid JSON.

{{
    "research_area":"",
    "difficulty":"",
    "novelty":"",
    "keywords":[],
    "datasets":[],
    "frameworks":[],
    "applications":[],
    "future_topics":[]
}}

Paper:

{paper_text}
"""

    response = ask_gemini(prompt)

    import json

    cleaned = (
        response
        .replace("```json","")
        .replace("```","")
        .strip()
    )

    return json.loads(cleaned)

    prompt = f"""
Read this research paper.

Return ONLY the main topic.

Example:

Vision Transformers

NOT a sentence.

Paper:

{paper_text}
"""

    topic = ask_gemini(prompt).strip()

    papers = search_similar_papers(topic)

    return {
        "topic": topic,
        "papers": papers
    }

@app.post("/chat")
def chat(data: dict):
    global paper_text

    if not paper_text:
        return {"answer": "Please upload a paper first."}

    question = data.get("question", "")

    prompt = f"""
Research Paper:

{paper_text}

Question:

{question}
"""

    answer = ask_gemini(prompt)

    return {
        "answer": answer
    }