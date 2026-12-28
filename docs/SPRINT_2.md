# Sprint 2 Plan

## Sprint Goal

A logged-in user can add a plant and see it on the dashboard with its watering status, and can water it.

## Sprint dates and capacity

- Dates: 2026-12-28 to 2026-12-29. Capacity: single developer, about 5 to 7 hours per day. Work that is unfinished at the end is recorded as incomplete.
## Selected backlog items

| Item | Issue | Acceptance criteria |
|---|---|---|
| US02 - Add Plant | [#2](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/2) | The plant name cannot be empty; the watering interval must be a positive integer; the plant belongs to the logged-in user. |
| US03 - View Plant Status Dashboard | [#3](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/3) | The dashboard lists the user's plants with a status (Healthy / Needs Watering) calculated from the current date and the next watering date. |
| US04 - Water Plant Action | [#4](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/4) | Watering a plant sets its last watered date to today and its status to Healthy. |
| Add logout | [#23](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/23) | Logging out clears the session and redirects to the login page; the dashboard needs a login again; logout is a POST request. |
| Log the user in automatically after registration (from peer feedback) | [#26](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/26) | After a successful registration the user is logged in and sent to the dashboard; a failed registration does not log the user in. |

## If time allows (in this order)

| Item | Issue | Note |
|---|---|---|
| US05 - Edit / Delete Plant | [#5](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/5) | Acceptance criteria are not written yet; they will be added to `docs/BACKLOG.md` before work starts (backlog change). |
| US06 - Filter Plants | [#6](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/6) | Same: criteria first. |
| US07 - Plant Care Notes | [#7](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/7) | Same: criteria first. |

## Backlog changes made at the start of Sprint 2 (2026-12-28)

- Added [#26](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/26) and selected it for this sprint, after peer feedback (see [FEEDBACK_LOG.md](FEEDBACK_LOG.md)).
- Added [#27](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/27) (common plant suggestions) from the same feedback; not planned for this sprint.
- CSRF protection ([#24](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/24)) moved to Sprint 3.

## Design documents for this sprint

- `docs/DOMAIN.md`: glossary, domain model and a context map (or the reason none is needed).
- `docs/DECISIONS.md`: architecture decisions with alternatives and consequences.

## Improvement experiment from Sprint 1

Planned in the Sprint 1 review: within the first two days, get peer feedback or a pull request review from a friend, and work in short daily sessions instead of one long session. Peer feedback was obtained on 2026-12-28 (see [FEEDBACK_LOG.md](FEEDBACK_LOG.md)). The outcome for both parts is evaluated in the Sprint 2 review.

## Working rules

- Each task gets its own branch and pull request; each pull request names its story.
- `git status` before every commit and `python -m pytest` before every pull request.
- Definition of Done: see `docs/TEAM_AGREEMENT.md`.