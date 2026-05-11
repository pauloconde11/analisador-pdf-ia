import pdfplumber
import io

async def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Lê o PDF diretamente da memória e extrai o texto de todas as páginas.
    """
    text_content = ""

    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_content += page_text + "\n"

    return text_content