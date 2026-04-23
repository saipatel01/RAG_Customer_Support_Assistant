from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import FakeEmbeddings

def store_chunks(chunks):
    embedding = FakeEmbeddings(size=384)
    db = Chroma.from_documents(chunks, embedding, persist_directory="chroma_db")
    return db