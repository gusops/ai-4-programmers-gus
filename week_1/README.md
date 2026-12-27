# Week 1 - Movie review sentiment

Follow the [root setup](../README.md) and set `OPENAI_API_KEY` in the root `.env`.
From the repository root in PowerShell, run

```powershell
py -3.14 -m week_1.movie_review_sentiment.movie_review_sentiment
```

The script prints a positive or negative label and a short explanation for each of three reviews.
Timing and errors go to `movie_review_sentiment/logs/`.
Results are saved in `movie_review_sentiment/output/sentiment_results.json`.
