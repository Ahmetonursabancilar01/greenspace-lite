# Sprint 1 Plan

## Sprint Goal

A user can register and log in to GreenSpace Lite.

## Sprint dates and capacity

- Date: Friday 2026-12-11. The sprint is carried out in one long working session of about 8 hours.
- Capacity: single developer, about 8 hours.
- Context: the course suggested an earlier timeline for Sprint 1 and sets no formal deadline. I started late because of workload, so the scope is kept small (US01 only). The repository history shows no activity between 2026-11-06 and 2026-12-05.

## Selected backlog items

- US01 - User Authentication ([issue #1](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/1)). Acceptance criteria from `docs/BACKLOG.md`: a valid email and a password of at least 6 characters are required; a successful login redirects to the dashboard.

## Planned tasks and estimates

Each task gets its own branch and pull request, and each pull request names US01. Estimates include the pull request, CI and review. The "Actual" column is filled in during the sprint review.

| Task | Estimate | Actual |
|---|---|---|
| Sprint plan (this document) | 0.5 h | |
| App skeleton (`app.py`) with a test | 1 h | |
| Database setup and `users` table | 1 h | |
| Registration with validation, hashed passwords, tests | 2.5 h | |
| Login with a session and redirect to the dashboard, tests | 2 h | |
| Sprint 1 review, retrospective and submission text | 1 h | |

Stretch goal: logout. If time runs short, it moves to Sprint 2.

## Not in this sprint

US02 to US07 (plants, dashboard, watering, editing, filtering, notes).

## Improvement experiment for this sprint

Before every commit, run `git status` and check the `On branch` line; before every pull request, run `python -m pytest` locally. Reason: on 2026-12-05 a commit was made on `main` by mistake (see `docs/PROCESS_LOG.md`). The outcome will be reported in the Sprint 1 review.

## Feedback plan

Ask one peer or intended user to try the application and link their written feedback here. If no outside feedback can be obtained this sprint, this document will say so and explain how it will be tried in Sprint 2.

## Definition of Done

See `docs/TEAM_AGREEMENT.md`.