import os
from dotenv import load_dotenv

from langchain_postgres import PGVector

load_dotenv()

DATABASE_URL = os.getenv("PGVECTOR_URL", os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/rag"))
COLLECTION_NAME = os.getenv("PGVECTOR_COLLECTION", os.getenv("COLLECTION_NAME", "pdf_documents"))

PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


def get_embeddings():
    """Retorna o modelo de embeddings configurado."""
    openai_key = os.getenv("OPENAI_API_KEY")
    google_key = os.getenv("GOOGLE_API_KEY")
    
    if openai_key:
        from langchain_openai import OpenAIEmbeddings
        return OpenAIEmbeddings(model="text-embedding-3-small")
    elif google_key:
        from langchain_google_genai import GoogleGenerativeAIEmbeddings
        return GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    else:
        raise ValueError("Configure OPENAI_API_KEY ou GOOGLE_API_KEY no .env")


def get_llm():
    """Retorna o modelo LLM configurado."""
    openai_key = os.getenv("OPENAI_API_KEY")
    google_key = os.getenv("GOOGLE_API_KEY")
    
    if openai_key:
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model="gpt-4o-mini", temperature=0)
    elif google_key:
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model="gemini-2.0-flash-lite", temperature=0)
    else:
        raise ValueError("Configure OPENAI_API_KEY ou GOOGLE_API_KEY no .env")


def search_prompt(question=None):
    """Busca contexto relevante no banco vetorial e retorna resposta do LLM."""
    if not question:
        return "Não tenho informações necessárias para responder sua pergunta."
    
    # Conecta ao banco vetorial
    embeddings = get_embeddings()
    vectorstore = PGVector(
        embeddings=embeddings,
        collection_name=COLLECTION_NAME,
        connection=DATABASE_URL,
    )
    
    # Busca os 10 resultados mais relevantes
    results = vectorstore.similarity_search_with_score(question, k=10)
    
    if not results:
        return "Não tenho informações necessárias para responder sua pergunta."
    
    # Concatena o contexto
    contexto = "\n\n".join([doc.page_content for doc, score in results])
    
    # Monta o prompt
    prompt = PROMPT_TEMPLATE.format(contexto=contexto, pergunta=question)
    
    # Chama o LLM
    llm = get_llm()
    response = llm.invoke(prompt)
    
    return response.content if hasattr(response, 'content') else str(response)


if __name__ == "__main__":
    pergunta = input("Digite sua pergunta: ")
    resposta = search_prompt(pergunta)
    print(f"\nRESPOSTA: {resposta}")