# GitHub Open Source Analytics

A Data Engineering project for extracting GitHub repository data,
transforming it, and loading it into PostgreSQL.

## Architecture

GitHub API
    ↓
Extract
    ↓
Transform
    ↓
Load
    ↓
PostgreSQL

## Tech Stack

- Python
- GitHub REST API
- PostgreSQL
- Docker
- uv

## Project Structure

```text
app/
├── extract/
├── transform/
├── load/
└── utils/

sql/
tests/
docker/
data/
dashboard/
docs/