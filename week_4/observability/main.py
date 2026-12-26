import asyncio
from uuid import uuid4

from langsmith import traceable, tracing_context
from langsmith.utils import LangSmithNotFoundError

from common.runtime import ActivityError, required, run, timed
from week_3.shareholder_letters import main as rag
from week_4.access import checked_client


@traceable(name="search_documents")
def search_documents(query, namespace, top_k=5):
    return rag.search_documents(query, namespace, top_k)


@traceable(name="ask_openai", run_type="llm")
def ask_openai(query, documents):
    return rag.ask_openai(query, documents)


@traceable(name="Shareholder letter Q&A")
def answer_question(query):
    documents = search_documents(query, rag.NAMESPACE)
    return {
        "query": query,
        "answer": ask_openai(query, documents),
        "scores": [score for _, score in documents],
    }


async def verify_trace(client, project, run_id):
    # LangSmith can take a few seconds to index a newly uploaded trace.
    for delay in (0, 1, 2, 4):
        await asyncio.sleep(delay)
        try:
            project_id = client.read_project(project_name=project).id
        except LangSmithNotFoundError:
            continue
        page = await client.runs.query(
            project_ids=[str(project_id)], trace_id=str(run_id),
            selects=["ID", "NAME", "END_TIME"],
        )
        completed = {step.name for step in page.items if step.end_time}
        if {"Shareholder letter Q&A", "search_documents", "ask_openai"} <= completed:
            return
    raise ActivityError("Could not verify the complete trace in LangSmith.")


def main():
    project = required("LANGSMITH_PROJECT")
    client = checked_client()
    run_id = uuid4()
    query = "In what year did Berkshire Hathaway first purchase Coca-Cola stock?"
    with tracing_context(enabled=True, project_name=project, client=client):
        result = answer_question(query, langsmith_extra={"run_id": run_id})
    with timed("LangSmith trace upload"):
        client.flush()
        asyncio.run(verify_trace(client, project, run_id))
    print(result["answer"])
    print(f"LangSmith project: {project}, run: {run_id}")
    return "answer.json", {
        **result, "project": project, "run_id": str(run_id), "trace_verified": True,
    }


if __name__ == "__main__":
    run(__file__, main)
