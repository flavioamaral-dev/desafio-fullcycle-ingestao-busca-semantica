# 🤖 Sistema de RAG - Ingestão e Busca Semântica em PDF

Sistema de Recuperação Aumentada por Geração (RAG) que permite ingerir documentos PDF em um banco vetorial e realizar buscas semânticas com respostas geradas por LLM.

## 📋 Funcionalidades

- **Ingestão de PDFs**: Carrega documentos PDF, divide em chunks e armazena em banco vetorial (PostgreSQL + pgVector)
- **Busca Semântica**: Realiza buscas por similaridade usando embeddings
- **Chat Interativo**: Interface de chat que responde perguntas baseadas no conteúdo do PDF

## 🏗️ Arquitetura

- **Banco de Dados**: PostgreSQL com extensão pgVector
- **Embeddings**: Suporte para OpenAI (text-embedding-3-small) ou Google (embedding-001)
- **LLM**: OpenAI (gpt-4o-mini) ou Google Gemini (gemini-2.0-flash-lite)
- **Framework**: LangChain para orquestração

## 📦 Pré-requisitos

- Python 3.13+
- Docker e Docker Compose
- Chave de API da OpenAI ou Google Gemini

## 🚀 Instalação e Configuração

### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd mba-ia-desafio-ingestao-busca
```

### 2. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
# Configurações de Banco de Dados PostgreSQL
PGVECTOR_URL=postgresql+psycopg://postgres:postgres@localhost:5432/rag
PGVECTOR_COLLECTION=gpt5_collection

# Configurações de PDF
PDF_PATH=document.pdf

# Chave da API OpenAI (recomendado)
OPENAI_API_KEY=sua_chave_aqui

# OU Chave da API Google (alternativa)
# GOOGLE_API_KEY=sua_chave_aqui
```

### 3. Inicie o banco de dados PostgreSQL

```bash
docker-compose up -d
```

Aguarde alguns segundos para o banco inicializar. Você pode verificar o status com:

```bash
docker-compose ps
```

### 4. Crie e ative o ambiente virtual

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

## 📖 Como Usar

### 1. Ingestão do PDF

Coloque seu arquivo PDF na raiz do projeto com o nome `document.pdf` (ou configure o caminho no `.env`).

Execute o script de ingestão:

```bash
python src/ingest.py
```

Saída esperada:
```
✓ 67 chunks ingeridos com sucesso!
```

### 2. Chat Interativo

Inicie o chat para fazer perguntas sobre o documento:

```bash
python src/chat.py
```

Exemplo de uso:
```
============================================================
🤖 CHAT - BUSCA SEMÂNTICA EM PDF
============================================================
Digite sua pergunta ou 'sair' para encerrar.
------------------------------------------------------------

Faça sua pergunta:

PERGUNTA: Qual empresa obteve o maior faturamento?

RESPOSTA: [Resposta baseada no conteúdo do PDF]

------------------------------------------------------------
```

Para sair, digite: `sair`, `exit`, `quit` ou `q`

## 📁 Estrutura do Projeto

```
mba-ia-desafio-ingestao-busca/
├── src/
│   ├── ingest.py          # Script de ingestão de PDF
│   ├── search.py          # Funções de busca semântica
│   └── chat.py            # Interface de chat interativo
├── docker-compose.yml     # Configuração do PostgreSQL
├── requirements.txt       # Dependências Python
├── .env                   # Variáveis de ambiente (não versionado)
└── README.md             # Este arquivo
```

## 🔧 Configurações Avançadas

### Personalizar o chunking

Edite `src/ingest.py`:

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,      # Tamanho do chunk
    chunk_overlap=150,    # Overlap entre chunks
    separators=["\n\n", "\n", " ", ""]
)
```

### Ajustar número de resultados

Edite `src/search.py`:

```python
results = vectorstore.similarity_search_with_score(question, k=10)  # Altere k
```

### Mudar temperatura do LLM

Edite `src/search.py`:

```python
return ChatOpenAI(model="gpt-4o-mini", temperature=0)  # 0 = mais determinístico
```

## 🐛 Troubleshooting

### Erro: "No module named 'langchain_postgres'"

Certifique-se de que o ambiente virtual está ativado:
```bash
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate      # Linux/Mac
```

### Erro: "password authentication failed"

Verifique se:
1. O Docker está rodando: `docker-compose ps`
2. As credenciais no `.env` estão corretas
3. A URL do banco está como: `postgresql+psycopg://postgres:postgres@localhost:5432/rag`

### Erro: "Configure OPENAI_API_KEY ou GOOGLE_API_KEY"

Adicione uma das chaves de API no arquivo `.env`

## 📊 Banco de Dados

O PostgreSQL com pgVector é executado via Docker:

- **Host**: localhost
- **Port**: 5432
- **Database**: rag
- **User**: postgres
- **Password**: postgres

Para acessar o banco:
```bash
docker exec -it postgres_rag psql -U postgres -d rag
```

## 🛑 Parar o Projeto

```bash
# Parar o banco de dados
docker-compose down

# Parar e remover volumes (apaga os dados)
docker-compose down -v
```

## 📝 Licença

Este projeto foi desenvolvido como parte do MBA em Engenharia de Software com IA - Full Cycle.

## 👤 Autor

Flávio Roberto Amaral

## 🤝 Contribuindo

Pull requests são bem-vindos! Para mudanças importantes, abra uma issue primeiro para discutir o que você gostaria de mudar.