
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "financial_reports"
DB_DIR = str(PROJECT_DIR / "vectorDB")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def load_documents():

    documents = []

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for file in DATA_DIR.iterdir():

        if file.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file))
            documents.extend(loader.load())

        elif file.suffix.lower() == ".txt":
            loader = TextLoader(
                str(file),
                encoding="utf-8"
            )
            documents.extend(loader.load())

    return documents


def create_vectorstore():

    documents = load_documents()

    if not documents:
        print("No financial documents found.")
        return None

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    vectorstore = Chroma(
        collection_name="financial_documents",
        embedding_function=embeddings,
        persist_directory=DB_DIR
    )

    # Prevent duplicate indexing on every startup.
    if vectorstore._collection.count() == 0:
        vectorstore.add_documents(chunks)
        print(f"Indexed {len(chunks)} document chunks.")
    else:
        print("Existing financial knowledge base loaded.")

    return vectorstore


def retrieve_information(query):

    vectorstore = Chroma(
        collection_name="financial_documents",
        embedding_function=embeddings,
        persist_directory=DB_DIR
    )

    results = vectorstore.similarity_search(
        query,
        k=3
    )

    if not results:
        return "No relevant financial information found."

    context = []

    for doc in results:
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "N/A")

        context.append(
            f"Source: {source}, Page: {page}\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(context)
