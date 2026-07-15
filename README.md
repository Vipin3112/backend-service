# Deployment Event Service

A FastAPI backend service that ingests, stores, and serves deployment event data.

The service provides APIs to query deployment history, filter deployments by service/status, and retrieve individual deployment details.

The project was built as part of the Zapier backend engineering assessment.

---

## Tech Stack

* Python 3.12+
* FastAPI
* Pydantic v2
* Uvicorn
* In-memory data store
* Pytest (for sanity tests)

---

## Features

* Deployment event ingestion using seeded mock data
* Query deployments
* Filter deployments by:

  * service
  * deployment status
* Pagination support
* Standardized API response format
* Centralized exception handling
* Layered backend architecture
* Environment-based configuration

---

# Getting Started

## Prerequisites

Ensure you have:

* Python 3.12+
* pip

---

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>

cd backend-service
```

---

### 2. Create virtual environment

```bash
python -m venv .venv
```

Activate the environment:

### macOS/Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Start the service

```bash
uvicorn app.main:app --reload
```

The service will start at:

```
http://localhost:8000
```

Swagger API documentation is available at:

```
http://localhost:8000/docs
```

---

# Project Structure

```
app/
│
├── api/              # HTTP routes
├── services/         # Business logic
├── repositories/     # Data access layer
├── models/           # Domain models
├── schemas/          # API request/response models
├── mappers/          # Domain to API transformations
├── database/         # Storage implementation
├── config/           # Application configuration
├── exceptions/       # Application exceptions
└── main.py           # FastAPI application entrypoint
```

---

# Architecture

The service follows a layered architecture:

```
             API Layer
                 |
                 v
          Service Layer
                 |
                 v
        Repository Layer
                 |
                 v
          Data Storage
```

Responsibilities:

### API Layer

Responsible for:

* HTTP request handling
* Request validation
* Response formatting

### Service Layer

Responsible for:

* Business logic
* Domain validations

### Repository Layer

Responsible for:

* Data retrieval
* Filtering
* Pagination

### Mapper Layer

Responsible for:

* Converting internal domain objects into API response models

---

# API Documentation

## Get Deployments

Returns a paginated list of deployment events.

### Request

```
GET /deployments
```

### Query Parameters

| Parameter | Description                 | Example     |
| --------- | --------------------------- | ----------- |
| service   | Filter by service name      | billing-api |
| status    | Filter by deployment status | success     |
| page      | Page number                 | 1           |
| page_size | Number of records per page  | 10          |

Example:

```bash
curl "http://localhost:8000/deployments?page=1&page_size=10"
```

Example response:

```json
{
  "success": true,
  "message": "Deployments fetched successfully",
  "data": [],
  "metadata": {
    "page": 1,
    "page_size": 10,
    "total_items": 50,
    "total_pages": 5
  }
}
```

---

## Get Deployment By ID

Returns details for a single deployment.

### Request

```
GET /deployments/{deployment_id}
```

Example:

```bash
curl http://localhost:8000/deployments/deploy_123
```

---

# Data Storage

The service currently uses an in-memory database.

This was chosen because:

* The assessment focuses on backend design and API behavior.
* It keeps local setup simple.
* It allows the service to start without external dependencies.

For a production system, this layer can be replaced with a persistent database implementation without changing API/service contracts.

---

# Configuration

Application configuration is managed through `settings.py`.

Environment-specific values can be provided using `.env`.

Examples:

```
DEFAULT_PAGE_SIZE=10
MAX_PAGE_SIZE=100
```

---

# Running Tests

Run sanity tests using:

```bash
pytest
```

