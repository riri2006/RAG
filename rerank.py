from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import cohere,os
load_dotenv()

CHUNK_SIZE=400
CHUNK_OVERLAP=120
COHERE_API=os.getenv("COHERE_API")

llm=ChatGroq(model="openai/gpt-oss-20b")

loader=PyMuPDFLoader(r"C:\Users\riddh\OneDrive\Desktop\RV\carteye.pdf")
docs=loader.load()

splitter=RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)
chunks=splitter.split_documents(docs)

embedding=OllamaEmbeddings(model="nomic-embed-text:latest")

vdb=Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    persist_directory="./Rerank.db"
)
query=input("Ask:")

reranker=cohere.ClientV2(api_key=COHERE_API)

def rerank(query,doc,k=3):
    result=reranker.rerank(
        query=query,
        documents=[d.page_content for d in doc],
        model="rerank-v5.0-pro",
        top_n=k
    )
    print(result.results.re)

docs=vdb.similarity_search(query,k=5)
rerank(query,docs)