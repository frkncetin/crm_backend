# CRM Backend Application

Professional CRM backend application built with FastAPI and Python 3.12.

## Project Structure

```
crm_backend/
├── app/
│   ├── api/                    # API endpoints
│   │   └── v1/
│   │       └── endpoints/      # Route handlers
│   ├── core/                   # Core configuration
│   ├── db/                     # Database configuration
│   ├── models/                 # SQLAlchemy models
│   ├── schemas/                # Pydantic schemas
│   ├── services/               # Business logic
│   ├── repositories/           # Data access layer
│   ├── utils/                  # Utility functions
│   └── middleware/             # Custom middleware
├── tests/                      # Test suite
│   ├── unit/                   # Unit tests
│   └── integration/            # Integration tests
├── alembic/                    # Database migrations
├── scripts/                    # Utility scripts
├── logs/                       # Application logs
├── requirements.txt            # Python dependencies
├── pyproject.toml             # Project configuration
└── .env.example               # Environment variables template

## Setup

1. Copy `.env.example` to `.env` and configure your environment variables
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `alembic upgrade head`
4. Start the application: `uvicorn app.main:app --reload`

## Requirements

- Python 3.12+
- PostgreSQL
- Redis

## Development

This project follows professional software engineering practices with a clean architecture pattern.
```
