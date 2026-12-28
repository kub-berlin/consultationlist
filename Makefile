.PHONY: ruff
ruff:
	cd backend && uv run ruff format
	cd backend && uv run ruff check --fix

.PHONY: backend-lint
backend-lint:
	cd backend && uv run ruff format --check .
	cd backend && uv run ruff check .

.PHONY: frontend-lint
frontend-lint:
	npm --prefix frontend run lint:check

.PHONY: frontend-test
frontend-test:
	npm --prefix frontend run test:unit

.PHONY: frontend-build
frontend-build:
	npm --prefix frontend run build

.PHONY: pre-commit
pre-commit:
	$(MAKE) backend-lint backend-test frontend-lint frontend-build frontend-test

PYTEST_MARKERS ?= not wip
.PHONY: backend-test
backend-test:
	cd backend && uv sync --group test
	cd backend && CONSULTATIONLIST_ENV_FILE=../.env.test uv run pytest -m "$(PYTEST_MARKERS)" -s

.PHONY: backend-test-only
backend-test-only:
	$(MAKE) backend-test PYTEST_MARKERS="only"

.PHONY: migrations
migrations:
	cd backend && CONSULTATIONLIST_ENV_FILE=../.env.dev uv run python manage.py makemigrations

.PHONY: dev
dev:
	docker compose -f docker-compose.dev.yml up --build --watch --force-recreate
	docker compose -f docker-compose.dev.yml down

.PHONY: install-hooks
install-hooks:
	git config --local core.hooksPath .githooks