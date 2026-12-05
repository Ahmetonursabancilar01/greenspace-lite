# Team Agreement & Definition of Done (DoD) — Individual Workflow

## 1. Individual Working Agreement & Discipline
Since **GreenSpace Lite** is developed as an individual project by a single developer (Ahmet Onur Sabancılar), the workflow is structured around personal accountability, strict version control discipline, and time management:
- **Version Control Discipline:** Every feature, bug fix, or documentation update must be developed in an isolated manner, committed with meaningful messages, and pushed regularly to the remote GitHub repository.
- **Task Transparency:** All tasks, user stories, and progress are tracked transparently through the GitHub Projects Kanban board to simulate an Agile/Scrumban workflow.
- **Quality Assurance:** Code must pass local unit tests (`pytest`) before being merged or finalized in the main branch.

## 2. Definition of Done (DoD)
* **Code & Documentation:** The code works and is documented in Markdown where needed.
* **Version Control:** The work is done on its own branch and enters `main` through a pull request. No direct pushes to `main`.
* **Testing:** `python -m pytest` passes locally and the CI check on the pull request is green.
* **Acceptance:** The acceptance criteria of the user story are met and shown (a test, or a screenshot in the pull request).
* **Review:** The pull request has a written review comment.
* **Security:** No passwords, tokens or personal data in the repository.
* **Traceability:** The pull request description names the user story it implements (for example US01).

## 3. Branch and Review Policy

* Branch names: `feature/us01-short-name` for stories, `docs/...` for documentation, `chore/...` for setup work.
* Every change goes through a pull request with a short description (what, why, how it was tested).
* The author writes a review comment on the pull request. When a peer is available, the peer's review is used and linked.
* A pull request is merged only when CI is green.
* Blocked work, problems and their dates are recorded in `docs/PROCESS_LOG.md`.