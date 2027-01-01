# Architecture Decisions

Each record has the context, the decision, the alternatives that were considered and the consequences. Records are not rewritten; a changed decision gets a new record.

## ADR-001: Database access with the built-in sqlite3 module

- Status: accepted. Decided on 2026-12-11 (Sprint 1, [PR #20](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/20)).
- Context: the product needs to store users and, from Sprint 2, plants. The data is small and there is a single table at first.
- Decision: use SQLite through Python's built-in `sqlite3` module, with parameterized SQL written by hand (`?` placeholders) and the schema in `schema.sql`.
- Alternative considered: SQLAlchemy (an ORM).
- Consequences: no extra dependency and little to learn, and tests can use a temporary database easily. The cost is repetitive SQL, and schema changes are manual: `CREATE TABLE IF NOT EXISTS` adds new tables but does not change existing ones. If the data model grows a lot, an ORM and migrations should be reconsidered.

## ADR-002: Server-rendered pages instead of a REST API

- Status: accepted. Decided at the start of the project; written down on 2026-12-28.
- Context: the product is used by people in a browser, and there is no external client or integration. The course asks for an API only where the product needs one.
- Decision: render HTML pages on the server with Flask and Jinja2 templates, and handle forms with normal POST requests.
- Alternative considered: a REST API with a separate front end (for example a single-page application).
- Consequences: fewer files and less to build for a small product. There is no public API, so a mobile app or an integration would need one later. Forms that change data need protection against forged requests (CSRF), which is recorded as [issue #24](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/24).

## ADR-003: Flask instead of Django

- Status: accepted. Decided at the start of the project; written down on 2026-12-28.
- Context: a small learning project with a single developer and a few pages.
- Decision: use Flask.
- Alternative considered: Django, which includes an ORM, an admin site and a ready-made authentication system.
- Consequences: Flask is small and easy to read, so each part of the application is visible. The cost is that registration, login and password handling are written by the project (see ADR-004), so their security is the project's responsibility.

## ADR-004: Password hashing and signed-cookie sessions

- Status: accepted. Decided on 2026-12-12 (Sprint 1, [PR #21](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/21) and [PR #22](https://github.com/Ahmetonursabancilar01/greenspace-lite/pull/22)); written down on 2026-12-28.
- Context: users must log in, and the repository is public, so no secret can be stored in it.
- Decision: store only password hashes (Werkzeug `generate_password_hash` and `check_password_hash`). Keep the login in Flask's signed-cookie session. The signing key comes from the `SECRET_KEY` environment variable, or is generated randomly at startup.
- Alternative considered: a login extension such as Flask-Login, or server-side sessions stored in the database.
- Consequences: simple and no secret in the repository. Without `SECRET_KEY`, every restart ends all sessions. The session cookie is signed but not encrypted, so only the user id is stored in it. Login attempts are not limited yet.

## ADR-005: Adding columns with a small migration at startup

- Status: accepted. Decided on 2026-12-29 (Sprint 2, US07).
- Context: US07 adds a `note` column to the `plants` table. Databases created earlier, including my own, already have that table, and `CREATE TABLE IF NOT EXISTS` does not change an existing table (the consequence noted in ADR-001).
- Decision: after running `schema.sql`, `init_db` checks the columns of `plants` and adds the `note` column with `ALTER TABLE` when it is missing. A test starts from an old table and checks that the column is added and the data is kept.
- Alternatives considered: running `ALTER TABLE` by hand on each database; a migration tool such as Alembic (it needs SQLAlchemy, see ADR-001); deleting the database (loses the data).
- Consequences: old databases are upgraded automatically when the application starts, and the step is safe to repeat. It only covers adding columns: renaming, removing or changing a column still needs a manual step or a real migration tool, and there is no record of which migrations were run.