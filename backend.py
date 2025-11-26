"""FastAPI backend for QA Agent (optional standalone mode)."""
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from agents.knowledge_base import KnowledgeBase
from agents.test_case_agent import TestCaseAgent
from agents.script_agent import ScriptAgent
import uvicorn
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Autonomous QA Agent API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global knowledge base instance
kb = KnowledgeBase()

# Request/Response models
class TestCaseRequest(BaseModel):
    query: str
    n_context: int = 5

class TestCaseResponse(BaseModel):
    test_cases: List[dict]
    context_used: List[dict]

class ScriptRequest(BaseModel):
    test_case: dict

class ScriptResponse(BaseModel):
    script: str

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Autonomous QA Agent API",
        "version": "1.0.0",
        "endpoints": [
            "/ingest",
            "/generate-test-cases",
            "/generate-script",
            "/health"
        ]
    }

@app.get("/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "kb_initialized": kb.collection is not None
    }

@app.post("/ingest")
async def ingest_documents(
    files: List[UploadFile] = File(...),
    html_file: Optional[UploadFile] = File(None)
):
    """Ingest documents into knowledge base."""
    try:
        docs = []
        
        # Process support documents
        for file in files:
            content = await file.read()
            docs.append({
                'content': content.decode('utf-8'),
                'filename': file.filename
            })
        
        # Process HTML file
        if html_file:
            html_content = await html_file.read()
            docs.append({
                'content': html_content.decode('utf-8'),
                'filename': html_file.filename
            })
        
        # Ingest into knowledge base
        kb.ingest_documents(docs)
        
        return {
            "status": "success",
            "message": f"Ingested {len(docs)} documents",
            "documents": [doc['filename'] for doc in docs]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-test-cases", response_model=TestCaseResponse)
async def generate_test_cases(request: TestCaseRequest):
    """Generate test cases based on query."""
    try:
        if not kb.collection:
            raise HTTPException(
                status_code=400,
                detail="Knowledge base not initialized. Please ingest documents first."
            )
        
        agent = TestCaseAgent(kb)
        result = agent.generate_test_cases(request.query, request.n_context)
        
        return TestCaseResponse(
            test_cases=result['test_cases'],
            context_used=result['context_used']
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-script", response_model=ScriptResponse)
async def generate_script(request: ScriptRequest):
    """Generate Selenium script for test case."""
    try:
        if not kb.collection:
            raise HTTPException(
                status_code=400,
                detail="Knowledge base not initialized. Please ingest documents first."
            )
        
        agent = ScriptAgent(kb)
        script = agent.generate_selenium_script(request.test_case)
        
        return ScriptResponse(script=script)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/clear")
async def clear_knowledge_base():
    """Clear the knowledge base."""
    try:
        kb.clear()
        return {"status": "success", "message": "Knowledge base cleared"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
