# Life Compass — Week 7, Option 2 project plan for a comprehensive AI proposal

## Canvas deadlines

Canvas displays deadlines in the account’s Central time zone. Both assignments are due shortly after midnight on Monday.

| Deliverable | Due (CST) | Points | What to submit |
| --- | --- | ---: | --- |
| [Final project — Option 2](https://springboardedu.instructure.com/courses/333/modules/items/32260) | Monday, December 28, 2026 at 12:59 a.m. | 100 | Direct link to a public GitHub or Bitbucket repository containing the proposal in `README.md`. No demo required. |
| [End-of-course reflection](https://springboardedu.instructure.com/courses/333/modules/items/32262) | Monday, December 28, 2026 at 12:59 a.m. | 10 | Submit the completed reflection worksheet separately as an accessible Google Docs link or file upload. |

The equivalent Pacific deadline is Sunday, December 27, 2026 at 10:59 p.m. PST.

## 1. Real-world problem, target users, and why it matters

People who journal or keep task lists can look back at individual days, but answering “When did I last make time for friends?” may take several pages of reading. Comparing attention across different parts of life requires sorting and counting those activities by hand.

Life Compass helps people who want to make balance a habit. They can describe their day in their own words, see which life aspects have the fewest recorded activities, and decide where to focus next. Only the user can tell whether a gap reflects missed opportunities or something they forgot to log.

## 2. Proposed web application, core features, and first-version scope

### Application overview

Life Compass uses a **React web app** for journaling, activity edits and the dashboard. A **Python API** verifies the user's identity, checks access to private records, calls the AI service and calculates activity counts and last-nurtured dates.

```mermaid
flowchart TD
    UI["React web app"] <-->|Sign in| Google["Google Authentication"]
    UI -->|Authenticated requests| API["Python API"]
    API -->|Journal pages, activities and dashboard data| UI
    API -->|Text to classify| AI["AI service"]
    AI -->|Activities with one life aspect each| API
    API <-->|Read and save user records| DB[("Private journal and activity data")]
```

### Seven life aspects

| Life aspect | What it covers in Life Compass |
| --- | --- |
| Faith (Fe) | Spiritual practice, inner peace, tranquility and stress relief |
| Mental Powers (Poderes Mentales) | Independent thinking, freedom, decision-making and leadership |
| Friendship (Amistad) | Social connections, empathy, earning admiration, communication and persuasion |
| Love (Amor) | Giving and receiving love with partners, children, parents and friends, and love of God |
| Wealth (Dinero) | Money, wisdom, appreciation of blessings, property and material possessions |
| Health (Salud) | Physical well-being, fitness, recreation, dancing and enjoyment |
| Sexuality and Vitality (Sexo) | Intimacy, pleasure, reproduction, physical strength and recovery |

### First release

- **Sign in** with Google to access a private journal and activity history.
- **Log an activity** by describing one completed task, or **write a journal entry** that can contain any number of activities.
- **Revisit journal pages** on a dedicated history screen, including entries that produced no activities.
- **Review activities** and use the Edit button beside the assigned life aspect to change it. Each activity belongs to exactly one aspect.
- **Explore the dashboard** with a slider offering Day, Week, Month, 3 months, 6 months, 1 year and Overall. Show counts for all seven aspects, including zeros, and highlight every aspect tied for the lowest count. Show the most recent recorded activity date for each aspect so users can see when they last nurtured it.

## 3. Current and AI-assisted workflows, inputs, outputs, and user decisions

Today, a person would reread their notes, identify completed activities, assign each to a life aspect and tally the results for the period of interest.

1. The user enters a single activity or saves a journal page.
2. The AI identifies completed activities and selects the single best-fitting aspect for each based on context. Future plans alone do not count. A single completed task produces one classification. A journal page can produce zero or more.
3. The app saves the journal page even when the AI finds no activities. After saving, it reports the number added, for example, “Journal entry saved. 0 activities added.”
4. The user can correct a classification. The dashboard then counts the activity under the corrected aspect only.
5. The user selects a time period, reviews the distribution and decides whether to change a habit or record something they missed.

## 4. Selected course AI capabilities and rationale for each

Activity extraction separates several actions in free-form writing. Classification maps each action to one of seven allowed values. Structured output lets the app validate the results and calculate counts and dates directly from saved records. Course references will be added after reviewing the weekly projects.

## 5. One or two sample prompts, expected responses, and output formats

### Sample prompt 1 — A short entry with a future plan

> Extract each distinct completed activity from the journal entry. Use the seven life aspect definitions above to choose exactly one aspect per activity. Ignore future intentions. Return JSON with an activities array. Return an empty array if nothing was completed.
>
> Journal entry “I meditated before breakfast and reviewed my budget. Tomorrow I want to go running.”

Expected response

```json
{
  "activities": [
    { "description": "Meditated before breakfast", "category": "faith" },
    { "description": "Reviewed my budget", "category": "wealth" }
  ]
}
```

For “Tomorrow I want to go running,” the expected response is `{"activities":[]}`.

### Sample prompt 2 — A full day with several activities

> Extract each distinct completed activity from the journal entry. Use the seven life aspect definitions above to choose exactly one aspect per activity. Ignore future intentions. Return JSON with an activities array.
>
> Journal entry “I woke up feeling a little scattered, so I spent ten minutes meditating before the kids got up. At lunch I caught up with my old friend Maya over coffee. We hadn't seen each other since she moved across town, and it felt good to laugh together again.
>
> After work I swam a few laps at the community pool. Back home, I transferred $50 into our emergency fund. The best part of the day was reading the last chapter of a mystery to my daughter at bedtime. She knew who did it all along! Tomorrow I want to call my dad and plan a weekend visit.”

Expected response

```json
{
  "activities": [
    { "description": "Meditated for ten minutes", "category": "faith" },
    { "description": "Caught up with Maya over coffee", "category": "friendship" },
    { "description": "Swam laps at the community pool", "category": "health" },
    { "description": "Transferred $50 into the emergency fund", "category": "wealth" },
    { "description": "Read a bedtime story to my daughter", "category": "love" }
  ]
}
```

## 6. Evaluation strategy, test cases, success metrics, and user feedback

Initial checks include a single task, a journal with several activities, an entry containing only plans and an activity that could fit two aspects. Verify that a correction moves one count between aspects without changing the total. Check that the slider includes aspects with zero activity in each period.

## 7. Data sources, privacy, security risks, and safeguards

Users supply journal text, activity descriptions and classification corrections. These records may contain intimate details. V1 will use Google sign-in and check record ownership on the server for reads and edits. Keep AI credentials on the server and exclude journal and activity text from application logs.

## 8. Reliability, failure handling, and human review

Validate that each returned activity has a description and exactly one recognized category. A valid empty array means no completed activities were identified. If processing fails, tell the user that classification failed instead of reporting zero activities. Users resolve ambiguous assignments through Edit.

## 9. Architecture and implementation plan, including data flow, models, tools, and integrations

## 10. Observability plan for performance, errors, and usage patterns

## 11. Design trade-offs, limitations, and future improvements

Counting each activity once keeps totals easy to interpret, but a walk with a friend might nurture both Health and Friendship. Counts also give a short call and a full day together the same weight. The dashboard describes recorded frequency. Users decide what balance means for them.

**V2 privacy feature.** Use AI to detect sensitive information, preview a redacted journal entry and ask whether the user wants to save that version. Before implementation, decide how to protect the original text during screening, since a remote AI provider could receive it before redaction.

## 12. README.md review, public repository access check, and Canvas submission
