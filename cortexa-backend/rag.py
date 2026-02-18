from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


# Initialize embedding model
embedding = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Create text splitter
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

# Vector DB (in-memory for now)
vector_store = Chroma(embedding_function=embedding)


def ingest_tabs(tabs):
    documents = []

    for tab in tabs:
        chunks = text_splitter.split_text(tab.text)
        documents.extend(chunks)

    vector_store.add_texts(documents)


def query_rag(query):
    results = vector_store.similarity_search(query, k=3)
    return [doc.page_content for doc in results]
