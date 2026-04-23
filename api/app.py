from ingestion.loader import load_pdf
from ingestion.chunking import chunk_docs
from vectorstore.chroma_store import store_chunks
from retrieval.retriever import get_retriever
from graph.workflow import build_graph

def main():
    docs = load_pdf("data/knowledge_base.pdf")
    chunks = chunk_docs(docs)
    db = store_chunks(chunks)

    retriever = get_retriever(db)
    graph = build_graph(retriever)

    print("\n💬 RAG Customer Support Ready!")

    while True:
        query = input("\nAsk: ")
        if query.lower() == "exit":
            break

        result = graph.invoke({"query": query})
        print("\n🤖 Answer:", result["answer"])


if __name__ == "__main__":
    main()