# Spec: Correct saved activities

## Goal

Let the writer correct the interpretation while preserving the source.

## Input / Output

Input:

- Verified session and UUID path IDs.
- POST /entries/{id}/activities: {description: nonblank string, category: [LifeAspect](classification.md)}
- PATCH /activities/{id}: one or both fields above.
- DELETE /activities/{id}: no body.

Output:

- Saved activity: {id: UUID, description: string, category: LifeAspect}
- POST: 201 saved activity. PATCH: 200 saved activity. DELETE: 204 with no body.

## Rules

- Verify ownership through the page. Apply extraction field rules. Keep initial AI category separately, null for manual additions. Never change page text or date.
- A manual addition closes pending attempts and marks the page complete. Lock the page to enforce at most one single-mode activity. Keep empty journals. Return an emptied single to review. Refresh history and dashboard after success.
- Reject unknown fields, missing required fields, empty patches, nulls and invalid categories with 422. Never infer missing values on creation.
- Return 401 without authentication and 404 for inaccessible or absent records. A second single-mode action returns 409.
- Move only the corrected count. Preserve the total on edits. Late worker results cannot replace a manual resolution.

## Test Cases

| # | Input | Expected output |
|---|---|---|
| 1 | Health to friendship | Move one count, preserve total |
| 2 | Add missed journal action | Increase total by one |
| 3 | Delete last journal action | Page remains visible |
| 4 | Null field or empty patch | 422, unchanged |
| 5 | Second single action | 409, original remains |
| 6 | Manual add before late AI response | Only manual action survives |
| 7 | Edit another owner's activity | 404, unchanged |
| 8 | Delete the sole single-mode activity | Page enters review, zero activities |
| 9 | Concurrent adds to an empty single | One 201, one 409, one row |
| 10 | Blank description on creation | 422, no new row |

## Constraints

- Language: Python 3.14 for the API and SQL for persistence.
- Dependencies: FastAPI, PostgreSQL and React. Reuse the classification field validators.
- Performance: One atomic mutation per request with zero provider calls.
- Style: Show inline errors beside the affected control. Keep the original prediction private.
