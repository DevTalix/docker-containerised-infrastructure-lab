# Infrastructure Architecture

## Project Overview

A containerised infrastructure environment built using Docker Compose, Nginx, FastAPI and PostgreSQL.

## Architecture Diagram

```mermaid
flowchart TD
    A[Client / Browser] --> B[Nginx Reverse Proxy]
    B --> C[Frontend Dashboard]
    B --> D[FastAPI Backend]
    D --> E[(PostgreSQL Database)]
    F[Docker Compose] -.-> B
    F -.-> D
    F -.-> E
