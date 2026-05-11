import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_community.callbacks.manager import get_openai_callback
from app.schemas import AnalysisResponse

load_dotenv()

async def analyze_document_with_llm(text: str, question: str, filename: str) -> dict:
    llm = ChatOpenAI(
        model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
        temperature=0.2 
    )
    
    parser = PydanticOutputParser(pydantic_object=AnalysisResponse)
    
    prompt = PromptTemplate(
        template="Você é um analista de BI extraindo insights de documentos corporativos.\n"
                 "Responda à pergunta do usuário com base exclusivamente no documento abaixo.\n\n"
                 "Nome do Documento: {filename}\n"
                 "Conteúdo: {text}\n\n"
                 "Pergunta: {question}\n\n"
                 "Diretrizes:\n"
                 "- Responda obrigatoriamente em Markdown válido com títulos, listas e destaques.\n"
                 "- O campo 'source' deve ser '{filename}'.\n"
                 "- Crie exatamente 3 perguntas de acompanhamento relevantes para o campo 'suggestions'.\n\n"
                 "{format_instructions}\n",
        input_variables=["text", "question", "filename"],
        partial_variables={"format_instructions": parser.get_format_instructions()}
    )
    
    chain = prompt | llm | parser
    
    with get_openai_callback() as cb:
        response = await chain.ainvoke({
            "text": text, 
            "question": question, 
            "filename": filename
        })
        
        result = response.model_dump()
        result["cost_estimate"] = {
            "total_tokens": cb.total_tokens,
            "prompt_tokens": cb.prompt_tokens,
            "completion_tokens": cb.completion_tokens,
            "total_cost_usd": cb.total_cost
        }
        
        return result