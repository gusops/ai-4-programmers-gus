# Week 4 - LangSmith

From the repository root, run `py -3.14 -m pip install --user -r requirements.txt`.
Set `OPENAI_API_KEY`, `LANGSMITH_API_KEY` and `LANGSMITH_PROJECT` in the root
`.env`. For AWS US set `LANGSMITH_ENDPOINT=https://aws.api.smith.langchain.com`.
Use a LangSmith personal token for the intended workspace. Leave
`LANGSMITH_TRACING=false` globally. Both activities check access before calling OpenAI.

## 1. Observability

Use the [Week 3 index](../week_3/README.md) with its existing Pinecone settings and letters.

```powershell
py -3.14 -m week_4.observability.main
```

This sends the question, passages and answer to LangSmith. Open the configured project
and inspect the Shareholder letter Q&A trace. The script checks for both search and
answer steps before saving `observability/output/answer.json` with the run ID.

## 2. News extraction evaluation

```powershell
py -3.14 -m week_4.evaluation.evaluation
```

The first run uploads the bundled CSV to the LangSmith dataset `news_dataset_class`.
Each run creates a `news_extraction_homework` experiment and sends six articles to OpenAI.
Each exact match on company, date, amount, product or service, and location earns
one fifth of the article score. Differences in wording or formatting can lower the score.
Compare predictions with the reference outputs in LangSmith. The local report is
`evaluation/output/evaluation.json`. Each activity keeps timing and errors in its own `logs/` folder.

The first live run matched 29 of 30 fields (96.7%). For Smart Grid Technologies,
the model returned "upgrade the electrical grid" where the reference used
"electrical grid upgrade". The exact-match evaluator counted that paraphrase as a miss.
