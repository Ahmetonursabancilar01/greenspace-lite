# Sprint 1 Review and Retrospective

## Sprint Goal

A user can register and log in to GreenSpace Lite. **Result: achieved.**

## Dates

- Sprint period: 2026-12-05 to 2026-12-12. Work days: 2026-12-05 (preparation: [PR #16](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/16), [PR #17](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/17)) and 2026-12-11 to 2026-12-12 (implementation: PR #18 to #22). Plan: [docs/SPRINT_1.md](SPRINT_1.md).

## Selected backlog items and outcome

| Item | Outcome |
|---|---|
| US01 - User Authentication ([issue #1](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/1)) | Done. Closed with a comment linking the pull requests. |
| Logout (stretch goal) | Not done. Moved to [issue #23](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/23). |
| CSRF protection | New item found during the sprint, moved to [issue #24](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/24). |

## Completed and incomplete work

Completed: Sprint plan, application skeleton, database and `users` table, registration with validation and hashed passwords, login with session, protected dashboard.

Incomplete: logout, CSRF protection, limit on failed login attempts, plant list on the dashboard (US03, not part of this sprint).

## Pull requests (one per task, each names US01)

| Task | Pull request |
|---|---|
| Sprint plan | [PR #18](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/18) |
| Application skeleton and test | [PR #19](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/19) |
| SQLite setup and `users` table | [PR #20](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/20) |
| Registration, hashed passwords | [PR #21](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/21) |
| Login, session, protected dashboard | [PR #22](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/22) |

## Acceptance criteria demonstrated

| Acceptance criterion (US01) | Evidence |
|---|---|
| A valid email is required | `test_register_rejects_invalid_email` (4 cases), PR #21 |
| A password of at least 6 characters is required | `test_register_rejects_short_password`, PR #21 |
| A valid registration creates a user | `test_register_with_valid_data_creates_user`, PR #21 |
| Passwords are stored hashed | `test_password_is_stored_hashed`, PR #21 |
| A duplicate email is rejected | `test_register_rejects_duplicate_email`, PR #21 |
| A successful login redirects to the dashboard | `test_successful_login_redirects_to_dashboard`, PR #22 |
| The dashboard needs a login | `test_dashboard_requires_login`, PR #22 |
| A wrong password or unknown email is rejected | `test_login_rejects_wrong_password`, `test_login_rejects_unknown_email`, PR #22 |

All criteria were also tried by hand in the browser with `python -m flask --app app run`.

## Test and CI results

- 20 automated tests pass locally with `python -m pytest`.
- The CI check "CI / test (pull_request)" passed on each pull request listed above. The runs are visible on the Checks tab of each pull request.

## Review feedback

- A written review was added to every pull request (self-review, because this is an individual project).
- Peer feedback: not available when this review was first written (2026-12-12). It was obtained on 2026-12-28 as verbal feedback, written down by me the same day. Summary and actions: [FEEDBACK_LOG.md](FEEDBACK_LOG.md). Main result: after registration the user should go straight to the dashboard ([issue #26](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/26)); the validation messages and the generic login error were found clear.

## Backlog changes (dated)

| Date | Change | Evidence |
|---|---|---|
| 2026-12-12 | Logout moved out of Sprint 1 and recorded as a new item | [Issue #23](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/23) |
| 2026-12-12 | CSRF protection added as a new item after noting the limit in the pull requests | [Issue #24](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/24) |
| 2026-12-12 | US01 closed with a comment linking the pull requests | [Issue #1](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/1) |

## Improvement experiment from the sprint plan

Planned: run `git status` and check the `On branch` line before every commit, and run `python -m pytest` locally before every pull request.

Outcome: it worked. All five sprint pull requests came from feature branches and nothing was committed on `main` by mistake (on 2026-12-05 this had happened, see [PROCESS_LOG.md](PROCESS_LOG.md)). Running the tests locally caught an `IndentationError` in `tests/test_auth.py` on 2026-12-12 before the commit, so the error never reached a pull request.

## Process problem (with dated evidence)

**Late start and work concentrated at the end.** After the Sprint 0 submission on 2026-11-06 there was no activity in the repository until 2026-12-05 (commit history of `main`). The Sprint 1 work was then done in one long session on 2026-12-11 to 2026-12-12. Effects: no time left to collect peer feedback before this review, and logout was dropped. Evidence: the gap in the [commit history](https://github.com/Ahmetonursabancilar01/greenspace-lite/commits/main) and the dates of pull requests #18 to #22.

Other problems from this period are recorded with dates in [PROCESS_LOG.md](PROCESS_LOG.md).

## What the product can do now

- A user can register with an email and a password of at least 6 characters. Passwords are stored only as hashes.
- A registered user can log in and sees a protected dashboard.
- Wrong credentials are rejected with one generic message.
- The dashboard cannot be opened without logging in.

## What remains uncertain

- No CSRF protection on the forms yet ([issue #24](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/24)).
- Without a `SECRET_KEY` environment variable the session key is random on every start, so sessions end when the server restarts.
- No logout and no limit on failed login attempts.
- Email validation uses a simple pattern.
- The application was only run locally. Several users at the same time, other browsers and devices, and the quality scenarios NFR-01 and NFR-02 have not been tested or measured yet.
- Only one peer has tried the application so far (2026-12-28, see [FEEDBACK_LOG.md](FEEDBACK_LOG.md)).

## Retrospective

**What went well**
- Small pull requests per task, each with tests and green CI, made problems easy to find and fix.
- Naming US01 in every pull request starts the traceability from story to pull request to test.

**What to improve**
- Starting late and leaving peer feedback for the last day.
- Task estimates were rough and the real time per task was not measured.

## Retrospective action for Sprint 2

Within the first two days of Sprint 2, ask a friend to review one pull request or try the application and link their written feedback, and work in short daily sessions instead of one long session. Evidence to check in the Sprint 2 review: the date of the feedback and the dates of the pull requests.