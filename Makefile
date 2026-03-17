.PHONY: dev dev-backend dev-frontend migrate migration test test-backend test-frontend generate-sdk lint format clean

# Full-stack development
dev:
	docker compose up -d db
	@echo "Waiting for PostgreSQL..."
	@sleep 2
	$(MAKE) migrate
	$(MAKE) dev-backend &
	$(MAKE) dev-frontend &
	wait

dev-backend:
	cd backend && uv run fastapi dev app/main.py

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
	docker compose down -v
	rm -rf frontend/node_modules frontend/.next
	rm -rf backend/.venv
