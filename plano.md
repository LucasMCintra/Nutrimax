# Area	Action Required	Rationale

1	Python Version	Upgrade to Python 3.12 and verify compatibility	Project spec requires Python 3.12; newer version brings performance, security, and library compatibility improvements

2	Environment Configuration	Create a production .env (or use secret manager) with:

• DATABASE_URL pointing to prod PostgreSQL

• JWT_SECRET_KEY (strong random)

• AI keys (GOOGLE_AI_STUDIO_API_KEY, GEMINI_API_KEY)

• ENVIRONMENT=production	Prevents hard‑coded dev values and accidental secret leakage

3	Database Migration	Run Alembic migrations on a fresh DB:

alembic upgrade head (or via manage script)	Ensures schema matches current code; new columns/constraints from recent commits must be applied

4	Backend Tests	Execute pytest in the virtual environment and ensure all tests pass	Guarantees core functionality (auth, CRUD, analysis, observability) works before production

5	Lint & Formatting	Run ruff check . && ruff format --check . and fix any warnings/errors	Enforces code quality and consistency per project rules

6	Docker Health Checks	Verify docker-compose up -d starts all services and healthchecks pass (postgres, backend, frontend)	Confirms containerized environment works end‑to‑end

7	Frontend Build & API Config	In frontend/:

• npm install

• Set REACT_APP_API_URL to the production backend URL (e.g., [https://api.nutrimax.com/api/v1](https://api.nutrimax.com/api/v1))

• npm run build and verify static files serve correctly	Frontend must point to the correct backend endpoint in production

8	Observability & Metrics	Confirm that AI provider metrics (execution time, retries, HTTP status) are being logged/exported (e.g., to Prometheus, Loki, or external service)	Production monitoring is critical for reliability

9	Security Review	Perform a quick security audit:

• Ensure no secret files are committed

• Verify CORS whitelist is appropriate for production origins

• Confirm rate‑limit / upload limits are enforced	Aligns with “never commit secrets” and “high usability & security” requirements

10	CI Pipeline Validation	Trigger the GitHub Actions workflow on main and ensure it passes all steps (tests, lint, build)	Guarantees that every push to main is automatically validated

11	Production‑Ready Server	Deploy using a production WSGI server (e.g., uvicorn with --workers or gunicorn) and configure proper process management (systemd, Docker, or cloud provider)	Ensures the API can handle concurrent requests and restarts gracefully

12	Documentation	Verify that docs/[spec.md](http://spec.md), docs/[api.md](http://api.md), and docs/[architecture.md](http://architecture.md) are up‑to‑date and reflect current endpoints, data models, and deployment steps	Documentation is part of “definição de pronto” for onboarding first users

📋 Immediate Next Actions (High‑Priority)

Create production .env (copy .env.example → .env and fill in real values).

Upgrade Python to 3.12 in a test environment; run pytest to confirm no breaking changes.

Run Alembic migrations on a fresh dev DB (alembic upgrade head).

Execute linting: ruff check . && ruff format --check . – fix any issues.

Run backend tests: pytest backend/tests/ – ensure 100 % pass.

Start Docker compose (docker-compose up -d) and verify health status of each container.

Configure frontend API URL and perform a production build (npm run build).

Once these items are completed and verified, the system will satisfy the “definição de pronto” criteria and be ready for the first users to start registering, logging meals, and viewing their progress dashboards.