.PHONY: dev dev-backend dev-frontend migrate migration test test-backend test-frontend generate-sdk lint format clean

# Full-stack development
dev:
	docker compose up --build

dev-backend:
	cd backend && uv run fastapi dev app/main.py --host 0.0.0.0 --port 8000

dev-frontend:
	cd frontend && bun run dev

# Database
migrate:
	cd backend && uv run alembic upgrade head

migration:
	cd backend && uv run alembic revision --autogenerate -m "$(msg)"

# Testing
test: test-backend test-frontend

test-backend:
	cd backend && uv run pytest -v

test-frontend:
	cd frontend && bun run type-check && bun run lint

# SDK generation (backend must be running on localhost:8000)
generate-sdk:
	cd backend && uv run python scripts/export_openapi.py
	cd frontend && bun run generate-sdk

# Linting & formatting
lint:
	cd backend && uv run ruff check .
	cd frontend && bun run lint

format:
	cd backend && uv run ruff format .
	cd frontend && bun run format

# Docker
up:
	docker compose up --build -d

down:
	docker compose down

clean:
	docker compose down -v --remove-orphans
