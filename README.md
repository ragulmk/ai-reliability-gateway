
# AI Reliability Gateway

## Overview

AI Reliability Gateway is a personal engineering project focused
on improving the reliability of AI-powered applications.

The project introduces a gateway between client applications
and AI providers to manage requests, handle provider failures,
monitor performance, and improve service reliability.

## Why I am building this project

AI applications depend on external providers that can experience
outages, latency issues, rate limits, and unexpected failures.

As a Site Reliability Engineer, I want to understand how these
systems can be designed, deployed, monitored, and operated
reliably in production.

## Current implementation

- FastAPI REST API
- Mock AI provider
- Request validation
- Unique request identifiers
- Provider latency measurement
- Health endpoint
- Automated API tests

The current version uses a simulated provider.
It does not require a real AI API key.

## Architecture

Client Application
|
v
AI Reliability Gateway
|
v
Mock AI Provider

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- pytest

## Getting Started

Clone the repository:

```bash
git clone https://github.com/ragulmk/ai-reliability-gateway.git

cd ai-reliability-gateway
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python -m uvicorn app.main:app --reload
```

API documentation:

http://localhost:8000/docs

## Testing

Run automated tests:

```bash
python -m pytest -v
```

## Project Roadmap

- [ ] External AI provider integration
- [ ] Request timeouts and retry policies
- [ ] Circuit breaker and provider failover
- [ ] Rate limiting and request management
- [ ] Prometheus metrics and Grafana dashboards
- [ ] OpenTelemetry distributed tracing
- [ ] Docker containerization
- [ ] CI/CD using GitHub Actions
- [ ] Kubernetes and GitOps deployment
- [ ] SLOs and resilience testing

## Project Status

Under active development.

This project is being built incrementally to understand
production engineering decisions, system failures, and
reliability trade-offs.
