from pydantic import BaseModel

QUESTION = (
    "I've been trying to reset my password for the past hour, but I keep getting "
    "an error message saying 'Invalid email format'. I'm using the same email "
    "I've always used, and I'm getting really frustrated. Can you help me figure "
    "out what's going on?"
)

TITLE = "Write a descriptive title of at most five words."
ANALYSIS = "Identify the main topic, customer's mood, information needed and challenges."
STRATEGY = "Outline a brief, empathetic strategy for helping this customer."
REPLY = (
    "Write a concise, empathetic customer reply with practical steps. "
    "Do not ask for sensitive information or claim access to the account."
)


class Analysis(BaseModel):
    topic: str
    mood: str
    information_needed: str
    challenges: str


class Ticket(BaseModel):
    title: str
    analysis: Analysis
    strategy: str
    response: str
