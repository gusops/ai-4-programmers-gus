import csv
import json
from pathlib import Path
from statistics import mean

from langsmith.evaluation import evaluate

from common.runtime import ActivityError, client, required, run, timed
from week_4.access import checked_client

DATASET = "news_dataset_class"
PREFIX = "news_extraction_homework"
PROMPT = """Extract company_name, date_of_transaction, amount, product_service and
location from the news article. Return a JSON object with these five string fields.
Use MM-DD-YYYY for dates, dollar amounts with commas, and city, state abbreviation
for US locations when both are available. Preserve the article's wording."""


def prepare_dataset(ls):
    with Path(__file__).with_name("news_dataset.csv").open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    examples = [
        {"inputs": {"news": row["news"]}, "outputs": {"output": row["output"]}}
        for row in rows
    ]
    if not ls.has_dataset(dataset_name=DATASET):
        ls.create_dataset(dataset_name=DATASET)
    existing = list(ls.list_examples(dataset_name=DATASET))
    if not existing:
        ls.create_examples(dataset_name=DATASET, examples=examples)
    else:
        actual = {item.inputs.get("news"): item.outputs.get("output") for item in existing}
        expected = {row["news"]: row["output"] for row in rows}
        if len(existing) != len(rows) or actual != expected:
            raise ActivityError("Existing LangSmith dataset differs from news_dataset.csv. Check its columns and rows.")
    return len(rows)


def make_call_to_llm(inputs):
    with timed("OpenAI news extraction"):
        response = client().chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": inputs["news"]},
            ],
        )
    return {"output": response.choices[0].message.content}


def parse_prediction(run):
    try:
        predicted = json.loads((run.outputs or {}).get("output"))
    except (ValueError, TypeError):
        return {}
    return predicted if isinstance(predicted, dict) else {}


def perform_eval(run, example):
    expected = json.loads(example.outputs["output"])
    predicted = parse_prediction(run)
    matches = sum(predicted.get(key) == value for key, value in expected.items())
    return {"key": "field_accuracy", "score": matches / len(expected) if expected else 0.0}


def main():
    required("OPENAI_API_KEY")
    ls = checked_client()
    with timed("LangSmith dataset setup"):
        count = prepare_dataset(ls)
    with timed("LangSmith evaluation"):
        results = evaluate(
            make_call_to_llm, data=DATASET, evaluators=[perform_eval],
            experiment_prefix=PREFIX, client=ls, max_concurrency=1,
        )
    articles = []
    for row in results:
        prediction = row["run"]
        feedback = row["evaluation_results"]["results"]
        if prediction.error or not feedback or feedback[0].score is None:
            raise ActivityError("An extraction or scoring step failed. Check the LangSmith experiment.")
        articles.append({
            "company": json.loads(row["example"].outputs["output"])["company_name"],
            "score": feedback[0].score,
            "prediction": parse_prediction(prediction),
        })
    if not articles or len(articles) != count:
        raise ActivityError("Incomplete experiment. Check the LangSmith dataset.")
    accuracy = mean(article["score"] for article in articles)
    print(f"Experiment: {results.experiment_name}")
    print(f"Mean field accuracy across {count} articles: {accuracy:.1%}")
    return "evaluation.json", {
        "experiment": results.experiment_name, "dataset": DATASET,
        "mean_field_accuracy": accuracy, "articles": articles,
    }


if __name__ == "__main__":
    run(__file__, main)
