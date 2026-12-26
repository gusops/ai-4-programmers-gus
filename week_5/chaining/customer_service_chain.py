from pydantic import BaseModel

from common.runtime import run
from week_5.structured import generate
from week_5.chaining.support import ANALYSIS, QUESTION, REPLY, STRATEGY, TITLE, Analysis, Ticket


class TextResult(BaseModel):
    text: str


def process_customer_question(question):
    title = generate("title", TITLE, question, TextResult).text
    analysis = generate("analysis", ANALYSIS, f"{title}\n{question}", Analysis)
    strategy = generate("strategy", STRATEGY, analysis.model_dump_json(), TextResult).text
    response = generate("reply", REPLY, f"Question: {question}\nStrategy: {strategy}", TextResult)
    return Ticket(title=title, analysis=analysis, strategy=strategy, response=response.text)


def main():
    ticket = process_customer_question(QUESTION)
    print(ticket.model_dump_json(indent=2))
    return "chain.json", {"question": QUESTION, **ticket.model_dump()}


if __name__ == "__main__":
    run(__file__, main)
