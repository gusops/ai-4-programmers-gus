# Spec: Calculate the distribution

## Goal

Identify the least-recorded aspects in a selected period.

## Input / Output

Input:

- GET /dashboard?period={period} with verified session.
- period: "day" | "week" | "month" | "3m" | "6m" | "1y" | "overall"
- Context: account time zone and current instant from an injected clock.

Output:

- 200: exactly seven rows in [aspect order](../../README.md).
- Row: {category: [LifeAspect](classification.md), count: nonnegative integer, last_recorded: ISO date or null, lowest: boolean}

## Rules

- Use local today and inclusive dates. Week starts Monday. Month through 1y start at the first of the month offset by 0, 2, 5 or 11 months. Overall has no lower bound.
- Filter counts by owner, entry date and current category. Compute the latest date across all periods for that owner. Include zeros and every minimum. Tests assume Monday 2026-03-02.
- Return 401 without a session or 422 for a missing, empty or unknown period. Never substitute a default for an invalid request.
- Use entry date even when classification completes later. No records means seven zero counts, seven null dates and every lowest flag true.
- Show a separate empty-period message. Never hide a previous last-recorded date just because this period has no activity.

## Test Cases

| # | Input | Expected output |
|---|---|---|
| 1 | Day with one swim today | Health 1, six tied at zero |
| 2 | Week with March 1 and 2 actions | Only March 2 counts |
| 3 | Month with February 28 and March 1 | Only March 1 counts |
| 4 | 3m, 6m, 1y | Start Jan 1 2026, Oct 1 2025, Apr 1 2025 |
| 5 | Overall with one per aspect | Seven tied at 1 |
| 6 | No records | Seven zeros, all lowest, seven null dates |
| 7 | Day with faith only on March 1 | Faith 0, latest March 1 |
| 8 | Missing or unknown period | 422 |
| 9 | Another owner logs a swim today, current owner has no entries | Seven zero counts and null dates |
| 10 | Activity dated yesterday classified today | Excluded from Day, included in Overall |

## Constraints

- Language: Python 3.14 for the API and SQL for persistence.
- Dependencies: FastAPI and PostgreSQL. No model calls or vector database.
- Performance: Use one grouped query for all seven categories with filtered counts and all-time maxima.
- Style: Return a stable row order. Freeze time in tests and display null as Never recorded.
