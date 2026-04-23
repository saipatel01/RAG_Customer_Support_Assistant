from langgraph.graph import StateGraph, END
from graph.state import GraphState

from retrieval.retriever import get_retriever
from llm.generator import generate_answer
from routing.router import should_escalate
from hitl.escalation import human_response

def process(state, retriever):
    docs = retriever.invoke(state["query"])
    context = " ".join([doc.page_content for doc in docs])

    if should_escalate(context, state["query"]):
        answer = human_response(state["query"])
    else:
        answer = generate_answer(state["query"], context)

    return {"query": state["query"], "context": context, "answer": answer}


def build_graph(retriever):
    builder = StateGraph(GraphState)

    builder.add_node("process", lambda state: process(state, retriever))

    builder.set_entry_point("process")
    builder.add_edge("process", END)

    return builder.compile()