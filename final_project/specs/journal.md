# Spec: Save a private entry

## Goal

Keep the original page available even if AI fails.

## Input / Output

Input:

- Verified session and account time zone. POST /entries requires all fields below.
- request_id: UUID
- mode: "journal" | "single"
- date: ISO date (YYYY-MM-DD)
- text: string
- processing: "manual" | "ai"
- GET /entries lists pages. GET or DELETE /entries/{id} takes a UUID.

Output:

- Entry: {id: UUID, date: ISO date, status: [processing state](processing.md), activities: [saved activity](review.md)[]}
- POST: 201 Entry on creation or 200 Entry on identical replay.
- GET: 200 Entry[] newest date first, or 200 Entry plus text: string for one page.
- DELETE: 204 with no body.

## Rules

- Derive owner from session. Reject future local dates, blank text and more than 5,000 Unicode code points. Default UI to manual until AI disclosure and opt-in.
- Commit before dispatch. Manual entries enter review and bypass AI. Use a unique owner/request pair. Reuse with different input returns 409.
- DELETE /entries/{id} returns 204 and removes dependent activities. Account closure removes all owned pages.
- Return 401 without a session and 404 for missing or inaccessible pages. Reject null, missing, malformed or extra creation fields with 422 before persistence.
- Count Unicode code points including spaces. Accept 1 through 5,000 if at least one is non-whitespace. Today is valid in the account time zone.
- Save AI entries as pending. On identical replay return the current entry without a second dispatch. Resolve concurrent requests using the same unique key.

## Test Cases

| # | Input | Expected output |
|---|---|---|
| 1 | Manual journal | Review, no model call |
| 2 | AI single for yesterday | Pending with original date |
| 3 | Null, missing or blank text | 422, no row |
| 4 | 5,000 then 5,001 characters | 201 then 422 |
| 5 | Simultaneous identical requests | One 201 and one 200, same ID |
| 6 | No session / another owner reads or deletes | 401 / 404, no changes |
| 7 | Same request ID, changed text | 409, existing entry unchanged |
| 8 | Tomorrow in the account zone | 422 even if server date differs |
| 9 | Delete an owned journal with two activities | 204, both activities removed |

## Constraints

- Language: Python 3.14 for the API and SQL for persistence.
- Dependencies: FastAPI, PostgreSQL and React. No model dependency on save.
- Performance: Acknowledge after commit without waiting for classification.
- Style: Keep unsaved text in the form. Exclude input from errors and telemetry.
