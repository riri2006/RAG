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

loader=PyMuPDFLoader(r"C:\Users\riddh\OneDrive\Desktop\RV\practice_Repo\Caterers_Poonam.pdf")
docs=loader.load()

splitter=RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)
chunks=splitter.split_documents(docs)

embedding=OllamaEmbeddings