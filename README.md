
# Containerised Infrastructure Management System

A containerised infrastructure monitoring and management project built using Docker, Docker Compose, Nginx, FastAPI and PostgreSQL.

## Project Overview

This project demonstrates how multiple infrastructure services can be deployed, connected, monitored and managed using containerisation.

It includes a web-based monitoring dashboard, a Python REST API, a PostgreSQL database and an Nginx reverse proxy.

## Architecture

See [Architecture Documentation](docs/architecture.md).

## Technology Stack

- **Operating Environment:** Ubuntu 26.04.1 LTS on WSL2
- **Containerisation:** Docker
- **Orchestration:** Docker Compose
- **Reverse Proxy:** Nginx
- **Backend:** Python, FastAPI
- **Database:** PostgreSQL 16
- **Frontend:** HTML, CSS, JavaScript
- **Version Control:** Git

## Features

- Multi-container infrastructure deployment.
- REST API health monitoring.
- PostgreSQL connectivity monitoring.
- Nginx reverse proxy configuration.
- Web-based infrastructure monitoring dashboard.
- Persistent PostgreSQL storage using Docker volumes.
- Container networking through a Docker bridge network.
- Environment-based configuration.

## Project Structure

```text
docker-containerised-infrastructure-lab/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── database.py
│   ├── Dockerfile
│   └── requirements.txt
├── database/
│   └── init/
│       └── 01-schema.sql
├── frontend/
│   └── index.html
├── nginx/
│   └── default.conf
├── docs/
│   └── architecture.md
├── scripts/
├── .env
├── .gitignore
└── docker-compose.yml
```

## Running the Project

### Prerequisites

- Ubuntu Linux or WSL2
- Docker
- Docker Compose

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/docker-containerised-infrastructure-lab.git
cd docker-containerised-infrastructure-lab
```

### 2. Configure environment variables

Create your local `.env` file using the required database configuration.

Do not commit credentials to GitHub.

### 3. Start the infrastructure

```bash
sudo docker compose up -d --build
```

### 4. Check container status

```bash
sudo docker compose ps
```

### 5. Access the dashboard

http://localhost:8080

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API information |
| `/health` | Backend health check |
| `/health/database` | Database connectivity check |
| `/docs` | Interactive API documentation |

## Testing

```bash
curl http://localhost:8080/health
curl http://localhost:8080/health/database
```

## Infrastructure Services

| Service | Container | Port |
|---|---|---|
| Nginx | infrastructure-nginx | 8080 |
| FastAPI | infrastructure-backend | 8000 |
| PostgreSQL | infrastructure-database | 5432 (internal) |

## Learning Outcomes

- Linux infrastructure administration.
- Docker container management.
- Docker Compose orchestration.
- Reverse proxy configuration.
- REST API development.
- PostgreSQL integration.
- Infrastructure health monitoring.
- Service networking and troubleshooting.

## Deployment Environment

Developed and tested locally using Ubuntu 26.04.1 LTS on WSL2.

This project is a portfolio lab and is not a production deployment.

## Author

Tendo Taliq

Software Developer | Infrastructure & Systems Engineering | AI Enthusiast
