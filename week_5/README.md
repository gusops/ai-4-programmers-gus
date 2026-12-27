# Week 5 - Chaining and human review

Follow the [root setup](../README.md) and set `OPENAI_API_KEY`. Run the commands
from the repository root in PowerShell. Each activity writes timings and errors
to its own `logs/` folder and replaces its JSON results after successful runs.

## 1. Customer service

```powershell
py -3.14 -m week_5.chaining.customer_service_chainless
py -3.14 -m week_5.chaining.customer_service_chain
```

Compare `chaining/output/chainless.json` and `chaining/output/chain.json`.
Both use the same password reset question and return a title, analysis, strategy and reply.

In one live test, the single call took 5.20 seconds. The four calls took 18.42 seconds,
including 10.63 seconds just for the strategy. Both replies suggested checking for
extra spaces and trying a different browser. The longer reply also promised escalation
without confirming support could provide it.

For a simple question, I would use one call. There is less code to maintain and fewer
requests that can fail. For complex requests, separate prompts make it easier to
debug or change a single step. Passing intermediate text between calls can increase
token costs. I measured time only, and these results are from one run.

## 2. Trip planner

```powershell
py -3.14 -m week_5.HITL.trip_planner
```

Enter `y` to accept or `n` to replace the destination, fictional flight or itinerary.
Enter a departure city when prompted. For manual flights, use 24-hour times like
`09:30`. For manual itineraries, enter two or three activities per day, such as
`Visit the museum; Walk in the park`.

The planner uses the chosen destination and arrival time for later suggestions.
The final plan is saved to `HITL/output/trip_plan.json`. No bookings are made.
