"""
A chromadb is an open-source AI search and vector database used to store embeddings, documents,
and metadata so apps can look up information by meaning rather than just exact keywords - RAG
"""
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import OPENAI_API_KEY

PERSIST_DIR = "chroma_store"
COLLECTION = "hr_collection"
FILEPATH = "1728286846_the_nestle_hr_policy_pdf_2012.pdf"


def get_vectorstore():
    """Create or return a vectorstore"""
    embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
    if os.path.exists(PERSIST_DIR):
        return Chroma(
            persist_directory=PERSIST_DIR,
            collection_name=COLLECTION,
            embedding_function=embeddings,
        )
    else:
        return create_vectorstore()


def create_vectorstore():
    """Create and return a vectorstore"""
    # load pdf
    pdf_loader = PyPDFLoader(FILEPATH)
    docs = pdf_loader.load()

    # split pages
    doc_splitter = RecursiveCharacterTextSplitter(chunk_size=1024, chunk_overlap=64)
    chunks = doc_splitter.split_documents(docs)

    # Embed documents
    embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)

    # Create ChromaDB instance from documents and embeddings
    vectorstore = Chroma.from_documents(
            documents=chunks,
            persist_directory=PERSIST_DIR,
            collection_name=COLLECTION,
            embedding=embeddings,
        )

    vectorstore.persist()

    return vectorstore


if __name__ == "__main__":
    test = create_vectorstore()

