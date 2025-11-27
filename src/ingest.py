"""
Script de Ingestão de PDF para Banco Vetorial
Lê um arquivo PDF, divide em chunks e armazena no PostgreSQL com pgVector
"""

import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_postgres import PGVector

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH", "document.pdf")
DATABASE_URL = os.getenv("PGVECTOR_URL", os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/rag"))
COLLECTION_NAME = os.getenv("PGVECTOR_COLLECTION", os.getenv("COLLECTION_NAME", "pdf_documents"))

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


def ingest_pdf():
    """Lê o PDF, divide em chunks e armazena no PostgreSQL com pgVector."""
    # Carrega o PDF
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()
    
    # Divide em chunks de 1000 caracteres com overlap de 150
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = text_splitter.split_documents(documents)
    
    # Gera embeddings e armazena no banco vetorial
    embeddings = get_embeddings()
    
    PGVector.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        connection=DATABASE_URL,
        pre_delete_collection=True,
    )
    
    print(f"{len(chunks)} chunks ingeridos com sucesso!")


if __name__ == "__main__":
    ingest_pdf()