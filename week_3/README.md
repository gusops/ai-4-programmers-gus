# Week 3 - Embeddings and retrieval

Follow the [root setup](../README.md) and set `OPENAI_API_KEY`. Run all commands
from the repository root in PowerShell. Each activity writes timing and errors
to its own `logs/` folder.

## Movie search

```powershell
py -3.14 -m week_3.embedding.main
```

FAISS ranks three movie descriptions for a prison movie query. The expected first match is The Shawshank Redemption.

## Shareholder letters

Set `PINECONE_API_KEY` and `PINECONE_INDEX_NAME` in the root `.env`. Use a dedicated
course index (default `test`). The first command creates it if missing on AWS us-east-1
(serverless, 1536 dimensions, cosine), embeds the 1987-1989 letters with OpenAI and
uploads passages to Pinecone's `chunks` namespace. Repeating it incurs embedding
costs and replaces matching passage IDs.

```powershell
py -3.14 -m week_3.shareholder_letters.main --ingest
```

After indexing, run this command for each search. If no passages appear immediately,
wait a few seconds and retry the search.

```powershell
py -3.14 -m week_3.shareholder_letters.main
```

The script prints match scores and asks when Berkshire first bought Coca-Cola stock.
The expected year is 1988.

## JSON results

- Movie rankings go to `embedding/output/search_results.json`.
- Upload counts go to `shareholder_letters/output/ingestion.json`.
- The question, answer and scores go to `shareholder_letters/output/answer.json`.
