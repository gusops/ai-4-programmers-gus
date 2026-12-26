# AI for Programmers

Personal solutions based on the ai-programmers course starters and sample data. See each week's README for commands.

| Week | Activities |
| --- | --- |
| 1 | [Movie review sentiment](week_1/README.md) |
| 2 | [Recipe ingredients](week_2/README.md) |
| 3 | [Embeddings and shareholder letter retrieval](week_3/README.md) |
| 4 | [Observability and evaluation](week_4/README.md) |
| 5 | [Chaining and human review](week_5/README.md) |
| Final | [Final project](final_project/) |

## Local setup

These Windows commands select standard Python 3.14 with the Python launcher. Run the weekly commands from this repository root.
Each script writes timing and error logs to the console and its own ignored `logs/` folder.
Files rotate at 5 MiB with three backups. API calls may incur charges.

From the repository root in PowerShell, run the following commands on a fresh clone.

```powershell
py -3.14 -m pip install --user -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

Set `OPENAI_API_KEY` in the root `.env` for Week 1. Add Pinecone credentials in Week 3 and LangSmith credentials in Week 4. Leave tracing off until the observability exercise. Keep secrets out of `.env.example`, which is shared through Git.

Repeat the pip command whenever dependencies change.

Each successful activity run saves its latest results in a JSON file under its own `output/` folder. Git ignores these files. The console shows the saved path.
