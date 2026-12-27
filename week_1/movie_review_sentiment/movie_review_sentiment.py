from typing import Literal

from pydantic import BaseModel, Field

from common.runtime import ActivityError, client, run, timed


class ReviewResult(BaseModel):
    thought: str = Field(description="One short sentence citing evidence from the review.")
    sentiment: Literal["positive", "negative"]


def analyze_sentiment(review):
    with timed("OpenAI sentiment"):
        response = client().responses.parse(
            model="gpt-4o-mini",
            instructions="Classify the overall movie review, weighing the final verdict.",
            input=review,
            text_format=ReviewResult,
        )
    result = response.output_parsed
    if not result or not result.thought.strip():
        raise ActivityError("No usable sentiment returned.")
    return result.model_dump()


def main():
    reviews = [
        "This film shouldn't work at all. It doesn't have much of a story and the whole "
        "dial up internet thing is incredibly dated. However Hanks and Ryan sell it beautifully.",
        "The movie was terrible. The acting was wooden, the plot made no sense, "
        "and I want my two hours back.",
        "An absolute masterpiece! The cinematography was stunning, the acting was superb, "
        "and the story kept me engaged from start to finish.",
    ]
    results = []
    for i, review in enumerate(reviews, 1):
        result = analyze_sentiment(review)
        results.append({"review": review, **result})
        print(f"Review {i}: {result['sentiment']}\nThought: {result['thought']}")
    return "sentiment_results.json", results


if __name__ == "__main__":
    run(__file__, main)
