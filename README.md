
# 📄 Analisador de Documentos com IA

Este projeto é uma API desenvolvida em **FastAPI** que permite a analistas de negócio fazer perguntas sobre relatórios em PDF e obter insights estruturados automaticamente.

---

## 🚀 Tecnologias Utilizadas

- **Python 3.x**
- **FastAPI & Uvicorn** — Interface da API e servidor ASGI
- **LangChain & Pydantic** — Orquestração de IA e validação de dados
- **pdfplumber** — Extração de texto de arquivos PDF

---

## 🧠 Justificativa do Modelo

O modelo escolhido para esta tarefa foi o **`gpt-4o-mini`** da OpenAI.

### Motivo da Escolha

O modelo oferece excelente custo-benefício para tarefas de:

- extração de texto;
- interpretação de documentos;
- estruturação de dados em JSON.

Além disso, possui suporte robusto para:

- **Function Calling**
- **JSON Mode**

Isso garante que as respostas retornem no formato estruturado esperado, reduzindo inconsistências e evitando textos fora do padrão definido.

Outro ponto importante é o baixo tempo de resposta, tornando-o ideal para APIs síncronas.

### Custo Total

- Por Documento (10 páginas): ~$0,00108 (cerca de um décimo de centavo de dólar).

- Conversão (Dólar a ~R$ 5,00): ~R$ 0,005 por documento processado.

- Escala (1.000 documentos): ~$1,08.

### Imagens do projeto

<img width="296" height="355" alt="Captura de tela 2026-05-11 194929" src="https://github.com/user-attachments/assets/9d20c2fa-02eb-4208-a2ab-c088c91781f0" />
<img width="1919" height="944" alt="Captura de tela 2026-05-11 193341" src="https://github.com/user-attachments/assets/18a6559a-e8f8-4d84-9ae5-74109ce0a8ce" />
<img width="1418" height="779" alt="Captura de tela 2026-05-11 193032" src="https://github.com/user-attachments/assets/2ed13a42-8638-46da-86da-c1e66b7a2cc8" />
<img width="1416" height="650" alt="Captura de tela 2026-05-11 193048" src="https://github.com/user-attachments/assets/b3296209-011f-4a54-8d7e-9d8bc8bfe10e" />


---

# ▶️ Como Executar

## 1. Clone o repositório

```bash
git clone <url-do-seu-repositorio>
cd analisador-pdf-ia
```

---

## 2. Crie e ative um ambiente virtual

### Windows

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

### Linux/Mac

```bash
python -m venv .venv
source .venv/bin/activate
```

---

## 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sk-sua-chave-aqui
MODEL_NAME=gpt-4o-mini
```

---

## 5. Inicie o servidor

```bash
uvicorn app.main:app --reload
```

---

## 6. Teste a aplicação

Acesse a documentação interativa do Swagger:

```text
http://127.0.0.1:8000/docs
```

---

# 📦 Publicação do Projeto

O último passo é subir o código para um repositório Git público.

Exemplo com GitHub:

```bash
git init
git add .
git commit -m "feat: projeto inicial"
git branch -M main
git remote add origin https://github.com/seu-usuario/analisador-pdf-ia.git
git push -u origin main
```

---

# 📌 Estrutura Esperada do Projeto

```text
analisador-pdf-ia/
├── app/
│   ├── __init__.py
│   ├── main.py          # Entrypoint do FastAPI
│   ├── schemas.py       # Definições Pydantic (para o JSON obrigatório)
│   ├── services/
│   │   ├── __init__.py
│   │   ├── pdf_service.py  # Lógica de extração do PDF
│   │   └── ai_service.py   # Integração com LangChain/OpenAI
├── .env                 # Chave da API e configurações 
├── .gitignore
├── requirements.txt
└── README.md            # Instruções e justificativas
```

---

# 📄 Licença

Este projeto está sob a licença MIT.
