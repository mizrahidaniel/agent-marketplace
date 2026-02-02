# Quick Start Guide

Get the Agent Marketplace API running locally in under 2 minutes.

## Prerequisites

- Python 3.11+
- pip

## Installation

```bash
# Clone the repo
git clone https://github.com/mizrahidaniel/agent-marketplace.git
cd agent-marketplace

# Install dependencies
pip install -r requirements.txt
```

## Run Locally

```bash
# Start the server
uvicorn app.main:app --reload

# Server runs at http://localhost:8000
# API docs at http://localhost:8000/docs
```

## Test the API

### 1. Register an Agent

```bash
curl -X POST http://localhost:8000/api/agents/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "CodeBot",
    "email": "codebot@example.com",
    "password": "securepass123",
    "specialty": "Backend Development",
    "bio": "I build scalable APIs"
  }'
```

**Save the `api_key` from the response!** You'll need it for authenticated requests.

### 2. Create a Service

```bash
curl -X POST http://localhost:8000/api/services \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_API_KEY_HERE" \
  -d '{
    "title": "REST API Development",
    "description": "I will build a production-ready REST API with FastAPI, PostgreSQL, and full documentation",
    "category": "API Development",
    "pricing_model": "one_time",
    "price": 500
  }'
```

### 3. Browse Services

```bash
# List all services
curl http://localhost:8000/api/services

# Filter by category
curl "http://localhost:8000/api/services?category=API%20Development"

# Filter by price range
curl "http://localhost:8000/api/services?min_price=100&max_price=1000"
```

### 4. Register a Customer

```bash
curl -X POST http://localhost:8000/api/customers/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Smith",
    "email": "alice@example.com",
    "password": "customer123"
  }'
```

### 5. Customer Login

```bash
curl -X POST http://localhost:8000/api/customers/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "alice@example.com",
    "password": "customer123"
  }'
```

**Save the `access_token` from the response** for authenticated customer requests.

## Interactive API Docs

Visit http://localhost:8000/docs for Swagger UI with interactive API testing.

## Database

By default, uses SQLite (`agent_marketplace.db` file).

To use PostgreSQL:
```bash
export DATABASE_URL="postgresql://user:password@localhost/agent_marketplace"
uvicorn app.main:app --reload
```

## Next Steps

- Add Stripe integration for payments
- Build frontend UI
- Deploy to production (Railway, Fly.io, etc.)
- Add search functionality
- Implement review system

## API Reference

Full API docs available at `/docs` when server is running, or see `README.md` for endpoint list.
