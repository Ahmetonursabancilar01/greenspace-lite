# Domain Model

This document describes the problem domain of GreenSpace Lite: the terms, the entities and rules, the use cases and the context map. Technical terms (Flask, CI, and so on) are in [GLOSSARY_AND_RISKS.md](GLOSSARY_AND_RISKS.md).

## Glossary of domain terms

| Term | Meaning |
|---|---|
| User | A person with an account (email and password) who tracks their own plants. |
| Plant | A plant owned by one user, with a name and a watering interval. |
| Watering interval | The number of days between two waterings of a plant (a positive whole number). |
| Last watered date | The date the plant was last watered. A new plant starts with today's date. |
| Next watering date | Last watered date plus the watering interval. |
| Status | Healthy if the next watering date is after today; Needs Watering if it is today or earlier. |
| Dashboard | The page where a logged-in user sees their plants and the status of each. |
| Watering | The action of recording that a plant was watered today. |
| Care note | A short optional text (at most 200 characters) about how to care for a plant. |

## Rules

- An email address belongs to one user only.
- A plant belongs to exactly one user, and a user sees only their own plants.
- A plant name cannot be empty and the watering interval must be a positive whole number.
- Status is calculated when the dashboard is shown; it is not stored.
- Watering sets the last watered date to today, so the status becomes Healthy.
- Assumption: a newly added plant starts with today as its last watered date, so it begins as Healthy.
- A care note is optional and has at most 200 characters.
## Domain model

```mermaid
erDiagram
    USER ||--o{ PLANT : owns
    USER {
        int id
        string email
        string password_hash
        datetime created_at
    }
    PLANT {
        int id
        int user_id
        string name
        int watering_interval_days
        date last_watered
        string note
    }
```

The `users` table exists since Sprint 1 ([schema.sql](../schema.sql)). The `plants` table is added in Sprint 2 with US02.

## Use-case view

The only actor is the user (a registered person); a visitor can register and log in.

| Use case | Story | State |
|---|---|---|
| Register | US01 | Done (Sprint 1) |
| Log in | US01 | Done (Sprint 1) |
| Log out | [#23](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/23) | Done (Sprint 2) |
| Add a plant | US02 | Done (Sprint 2) |
| View plants and their status | US03 | Done (Sprint 2) |
| Water a plant | US04 | Done (Sprint 2) |
| Edit or delete a plant | US05 | Done (Sprint 2) |
| Filter plants that need watering | US06 | Done (Sprint 2) |
| Add a care note to a plant | US07 | Done (Sprint 2) |

## Context map

A context map is not needed. GreenSpace Lite is one application with one database and one domain (plant care tracking). There are no other systems or teams whose models it must be kept apart from or translated to, so there are no relationships between contexts to map. Accounts and login are part of the same context. If an external system is added later (the weather integration is out of scope for now), a context map should be drawn then.