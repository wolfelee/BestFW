# BestFW - Full-Stack Development Framework

## Project Overview

AI-agent friendly full-stack template for rapid business feature development.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 15 (App Router) + TypeScript strict + Tailwind CSS v4 + shadcn/ui |
| Backend | Python 3.12+ + FastAPI + Pydantic v2 + SQLAlchemy 2.0 async |
| Database | PostgreSQL 17 + Alembic migrations |
| Auth | HttpOnly cookies + JWT access token + server-stored refresh sessions |
| API Sharing | OpenAPI export + @hey-api/openapi-ts generated TypeScript SDK |
| Frontend PM | bun |
| Backend PM | uv |

## Project Structure

- `frontend/` - Next.js app with App Router
- `backend/` - FastAPI application
  - `app/core/` - Config, security, exceptions
  - `app/api/` - Route handlers (versioned under v1/)
  - `app/models/` - SQLAlchemy ORM models
  - `app/schemas/` - Pydantic request/response models
  - `app/services/` - Business logic layer
  - `app/db/` - Database connection

## Common Commands

```bash
# Full-stack dev (Dockerized, cross-platform)
make dev

# Backend only
cd backend && uv run fastapi dev app/main.py

# Frontend only
cd frontend && bun run dev

# Database
make migrate                    # Run migrations
make migration msg="add_table"  # Create new migration

# Testing
make test                       # Run all tests
cd backend && uv run pytest -v  # Backend tests only

# SDK generation
make generate-sdk

# Linting & formatting
make lint
make format
```

## Coding Conventions

### Backend (Python)
- Use `Mapped[]` + `mapped_column()` for SQLAlchemy models (2.0 style)
- Use `Annotated` type aliases for FastAPI dependencies
- All services are async functions, not classes
- Use Pydantic v2 `model_config = ConfigDict(from_attributes=True)`
- Raise `AppException` subclasses, never raw `HTTPException`
- Use structlog for all logging

### Frontend (TypeScript)
- TypeScript strict mode with `noUncheckedIndexedAccess`
- Use `@/` path alias for imports
- Use server components by default, `"use client"` only when interactivity is required
- Use the generated SDK from `@/generated/` for browser-initiated API calls
- Use server-side fetch with forwarded cookies for auth-aware server components
- Use shadcn/ui components from `@/components/ui/`
- Tailwind v4 CSS-first config (no tailwind.config.js)

### General
- API routes are versioned under `/api/v1/`
- All new features need corresponding tests
- Database changes require Alembic migrations
- Never commit `.env` files
- Commit Alembic migrations and keep generated SDK synchronized with `make generate-sdk`
