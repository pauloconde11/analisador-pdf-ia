# app/main.py
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from app.schemas import AnalysisResponse
from app.services.pdf_service import extract_text_from_pdf
from app.services.ai_service import analyze_document_with_llm

app = FastAPI(title="Analisador de Documentos com IA")

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_pdf(
    question: str = Form(...), 
    file: UploadFile = File(...)
):
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="O arquivo deve ser um PDF.")
    
    try:
        file_bytes = await file.read()
        extracted_text = await extract_text_from_pdf(file_bytes)
        
        if not extracted_text.strip():
            raise HTTPException(status_code=400, detail="Não foi possível extrair texto do PDF.")

        response = await analyze_document_with_llm(
            text=extracted_text, 
            question=question, 
            filename=file.filename
        )
        
        return response
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")