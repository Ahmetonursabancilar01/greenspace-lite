# Feedback Log

Feedback on the product, recorded with date, source and outcome. People are not named because the repository is public.

## 2026-12-28, about 02:00: a peer tried registration and login

- Source: a peer.
- Form: verbal feedback, written down by me the same day. It was not written by the peer.
- Version tried: the Sprint 1 version (tag `sprint-1`: registration, login, placeholder dashboard).

| Finding | Type | Outcome |
|---|---|---|
| After registering, the user is sent to the login page instead of the dashboard. This was confusing. | Problem | New backlog item [#26](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/26): log the user in automatically after registration (planned for Sprint 2). |
| The validation messages were clear: missing `@`, an invalid format such as `gmailcom`, and a password shorter than 6 characters. | Positive | No change. |
| The generic message "Invalid email or password" was seen as good for privacy, because it does not say which part is wrong. | Positive | No change. |
| The dashboard was expected to list plants. | Expectation | Already planned as US03 ([#3](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/3)). |
| Idea: show popular plants to a new user so the first list can be built faster. | Idea | New backlog item [#27](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/27): a fixed list of common plants with a default watering interval (not planned for Sprint 2). |

Limits of this feedback: one person, verbal, and only the Sprint 1 version.