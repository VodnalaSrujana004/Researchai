# 📄 ResearchAI - AI Research Paper Assistant

> An advanced AI-powered assistant designed specifically for researchers to automate academic literature summarization and provide an interactive chat interface using Retrieval-Augmented Generation (RAG).

**Prepared by:** Srujana

---

## 🚀 Overview

Researchers and students spend a significant amount of time reading and attempting to comprehensively understand complex research papers. The sheer volume and density of information often lead to cognitive overload. 

**ResearchAI** mitigates this bottleneck by automating the literature review process. It systematically extracts vital structural elements from dense academic texts and provides an interactive AI-driven interface over uploaded PDF documents, enabling users to ask specific questions and receive grounded, context-aware answers.

## ✨ Features

### Currently Supported
*   **Automated Summarization:** Instantly generates a structured, concise six-point summary of the document's core concepts.
*   **Key Insights Extraction:** Automatically extracts exactly 4 Key Contributions, 4 Limitations, and 4 Future Work points.
*   **Interactive Contextual Chat (RAG):** Ask specific, ad-hoc questions about the paper and receive answers based strictly on the uploaded document.
*   **Robust Document Processing:** Highly accurate text extraction maintaining structural integrity.

### 🚧 Work in Progress (Not Yet Implemented)
*   **Similar Papers Module:** Automatic recommendation of related academic literature.
*   **PDF Report Export & Sharing:** Functionality to compile and share AI-generated summaries and chat logs natively as PDFs.

---

## 🏗️ System Architecture & Tech Stack

The system is built upon a decoupled client-server architecture:

### Frontend
*   **Framework:** Next.js & React
*   **Styling:** Tailwind CSS

### Backend
*   **Framework:** FastAPI
*   **Document Processing:** PyMuPDF
*   **Orchestration:** LangChain
*   **Vector Database:** FAISS (Facebook AI Similarity Search)
*   **Language Model:** Gemini API

---

## ⚙️ Prompt Design

The efficacy of the application relies heavily on strict prompt engineering. Standard LLM outputs are unstructured, which poses a significant challenge when attempting to populate a structured frontend interface. 

To bridge this gap, the system explicitly instructs the Gemini LLM to return its response as a **structured JSON object**. By enforcing this exact JSON structure (summaries, contributions, limitations, future work), the Next.js frontend reliably parses the payload and renders UI components without runtime errors.

---

## 🛠️ Local Development & Setup

*(Standard hypothetical setup instructions based on the architecture)*

### Prerequisites
*   Node.js (v18+)
*   Python (3.9+)
*   Gemini API Key

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/ResearchAI.git
cd ResearchAI
```

### 2. Backend Setup (FastAPI)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
```
Create a `.env` file in the `backend` directory and add your API key:
```env
GEMINI_API_KEY=your_api_key_here
```
Run the FastAPI server:
```bash
uvicorn main:app --reload
```

### 3. Frontend Setup (Next.js)
```bash
cd frontend
npm install
npm run dev
```
The application will be available at `http://localhost:3000`.

---

## ⚠️ Known Challenges
*   **API Quotas:** Operating within the free-tier quota limits of the Gemini API requires careful token management during large document processing.
*   **JSON Parsing Reliability:** LLMs occasionally inject conversational text alongside JSON payloads, requiring robust backend error handling.
*   **Frontend Hydration:** Managing synchronization between server-side rendered content and client-side state in Next.js.

---

## 🗺️ Future Enhancements
*   **Multi-LLM Support:** Refactor the backend architecture to support multiple LLM providers (e.g., OpenAI, Anthropic).
*   **Multi-Document Chat:** Enhance the RAG pipeline to handle multiple documents simultaneously for comprehensive literature reviews.
*   **User Authentication & History:** Database integration to save uploaded documents and chat histories.
*   **Citation Generation:** Provide exact citations pointing users to the specific page and paragraph in the PDF where the AI sourced its answer.
