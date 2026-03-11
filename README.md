# Customer Data Pipeline Assessment

## Overview

This project implements a simple **data pipeline using Dockerized microservices**.
The pipeline retrieves customer data from a mock API, processes it through a FastAPI ingestion service, and stores it in a PostgreSQL database.

Architecture flow:

Flask Mock Server → FastAPI Pipeline → PostgreSQL → API Query Response

This solution demonstrates:

* REST API development
* Data ingestion pipelines
* Database modeling with SQLAlchemy
* Docker-based microservice orchestration

---

# Architecture

Services included in this project:

### 1. Flask Mock Server

Provides a REST API that serves customer data from a JSON file.

Features:

* Pagination support
* Single customer lookup
* Health check endpoint

Runs on:
http://localhost:5000

Endpoints:

GET /api/customers?page=1&limit=10
GET /api/customers/{customer_id}
GET /api/health

---

### 2. FastAPI Pipeline Service

Responsible for ingesting customer data from the Flask service and storing it in PostgreSQL.

Features:

* Automatic pagination ingestion
* Upsert logic (update if record exists)
* Database storage using SQLAlchemy
* API endpoints to query stored data
* Health check endpoint

Runs on:
http://localhost:8000

Endpoints:

POST /api/ingest
GET /api/customers?page=1&limit=10
GET /api/customers/{customer_id}
GET /api/health

---

### 3. PostgreSQL Database

Stores ingested customer records.

Database name:
customer_db

Table:
customers

Schema:

customer_id VARCHAR(50) PRIMARY KEY
first_name VARCHAR(100) NOT NULL
last_name VARCHAR(100) NOT NULL
email VARCHAR(255) NOT NULL
phone VARCHAR(20)
address TEXT
date_of_birth DATE
account_balance DECIMAL(15,2)
created_at TIMESTAMP

---

# Project Structure

```
project-root/

docker-compose.yml

mock-server/
├── app.py
├── data/customers.json
├── Dockerfile
└── requirements.txt

pipeline-service/
├── main.py
├── database.py
├── models/customer.py
├── services/ingestion.py
├── Dockerfile
└── requirements.txt
```

---

# Setup Instructions

## Prerequisites

* Docker Desktop
* Docker Compose
* Git

---

## Run the Services

Start all services:

docker-compose up --build

This will start:

Flask mock server
FastAPI ingestion service
PostgreSQL database

---

# Testing the Services

### 1. Test Flask API

curl "http://localhost:5000/api/customers?page=1&limit=5"

Expected response:

JSON list of customers with pagination metadata.

---

### 2. Ingest Data

Run the ingestion pipeline:

curl -X POST http://localhost:8000/api/ingest

Expected response:

{
"status": "success",
"records_processed": 20
}

---

### 3. Query Customers

curl "http://localhost:8000/api/customers?page=1&limit=5"

---

### 4. Get Single Customer

curl http://localhost:8000/api/customers/CUST001

---

### 5. Health Check

curl http://localhost:8000/api/health

Response:

{
"status": "ok"
}

---

# Design Decisions

### Pagination Handling

The ingestion service automatically loops through paginated responses from the Flask API to ensure all records are processed.

### Upsert Logic

If a customer record already exists, it is updated instead of creating duplicates. This allows the ingestion pipeline to be safely re-run.

### Docker Networking

Services communicate using Docker service names:

mock-server
postgres

This allows containers to communicate within the Docker network.

---

# Future Improvements

Possible enhancements for production environments:

* Implement retry logic for database connection
* Add asynchronous ingestion
* Introduce message queues (Kafka / RabbitMQ)
* Implement background jobs using Celery
* Add monitoring and logging
* Add unit tests

---

# Author

Ronald Tampubolon
Backend Developer
