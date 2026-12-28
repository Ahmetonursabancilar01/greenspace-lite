# Initial Product Backlog

This backlog contains the initial prioritized user stories for GreenSpace Lite, broken down into manageable deliverables for Sprints 1 through 3.

## 1. High Priority (MVP Core)
- **US01 - User Authentication:** As a user, I want to register and log in so that my plant data is saved securely.
  - *Acceptance Criteria:* User must provide a valid email and password (min 6 chars). Successful login redirects to dashboard.
- **US02 - Add Plant:** As a user, I want to add a plant with a name and watering frequency (in days) so that I can track its schedule.
  - *Acceptance Criteria:* Plant name cannot be empty; watering interval must be a positive integer.
- **US03 - View Plant Status Dashboard:** As a user, I want to see a list of my plants with visual indicators (🟢 Healthy / 🔴 Needs Water) so that I know which plants require attention.
  - *Acceptance Criteria:* Dashboard automatically calculates status based on current date vs. next watering date.
- **US04 - Water Plant Action:** As a user, I want to click a "Water" button on a plant so that its last watered date resets to today.
  - *Acceptance Criteria:* Clicking "Water" updates database timestamp instantly and changes status indicator to 🟢 Healthy.

## 2. Medium Priority (Enhancements)
- **US05 - Edit / Delete Plant:** As a user, I want to update a plant's details or remove it if I no longer have it.
- **US06 - Filter Plants:** As a user, I want to filter my dashboard to show only plants that need watering today.

## 3. Low Priority (Post-MVP / Optional)
- **US07 - Plant Care Notes:** As a user, I want to add short notes to a plant (e.g., "needs indirect sunlight").

---

## 4. Measurable Quality Scenarios
- **NFR-01 (Performance):** The plant status dashboard must load all user plant records within 500ms under standard local operating conditions.
- **NFR-02 (Reliability/Data Integrity):** The SQLite database must retain user authentication tokens and plant status correctly across web server restarts with 0% data loss.

## 5. Acceptance criteria added in Sprint 2 (2026-12-28)

These stories had no acceptance criteria. They were written before work on them started, as a backlog change.

### US05 - Edit / Delete Plant ([#5](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/5))

- A logged-in user can open an edit page for one of their plants and change its name and watering interval.
- The same rules as adding apply: the name cannot be empty and the interval must be a positive whole number.
- Editing does not change the last watered date.
- A logged-in user can delete one of their plants. Deleting is a POST request.
- A user cannot edit or delete another user's plant, or a plant that does not exist (the response is 404).
- Editing and deleting need a login.

### US06 - Filter Plants ([#6](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/6))

- The dashboard has a filter that shows only the plants whose status is Needs Watering.
- Without the filter, all of the user's plants are shown.
- The filter uses the same status rule as the dashboard.
- When the filter is on and no plant needs watering, a message says so.
- The filter only ever shows the logged-in user's own plants.

### US07 - Plant Care Notes ([#7](https://github.com/Ahmetonursabancilar01/greenspace-lite/issues/7))

- A user can add a short care note (at most 200 characters) to a plant, and change or remove it later.
- A note longer than 200 characters is rejected with a message.
- The note is shown on the dashboard, with special characters escaped.
- Only the owner of a plant can change its note.
- Note for the implementation: the note is stored in a new column of the `plants` table. Databases created earlier need a manual migration (`ALTER TABLE`), because `CREATE TABLE IF NOT EXISTS` does not change existing tables (see ADR-001 in `docs/DECISIONS.md`).