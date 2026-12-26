from common.runtime import run
from week_5.structured import generate
from week_5.chaining.support import ANALYSIS, QUESTION, REPLY, STRATEGY, TITLE, Ticket


def process_customer_question(question):
    instructions = " ".join([TITLE, ANALYSIS, STRATEGY, REPLY])
    return generate("single response", instructions, question, Ticket)


def main():
    ticket = process_customer_question(QUESTION)
    print(ticket.model_dump_json(indent=2))
    return "chainless.json", {"question": QUESTION, **ticket.model_dump()}


if __name__ == "__main__":
    run(__file__, main)
