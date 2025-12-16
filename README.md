# Docker Shopping List API

A dockerized shopping list application with two FastAPI servers demonstrating Docker volumes and bind mounts.

## Project Structure

```
week9_docker/
├── server1/          # Basic shopping list API
│   ├── main.py
│   ├── Dockerfile
│   └── requirements.txt
├── server2/          # Shopping list API with backup feature
│   ├── main.py
│   ├── Dockerfile
│   ├── data/         # Bind mount for backups
│   └── requirements.txt
└── docker_commands.md
```

## Features

**Server 1 (port 8001)**
- `GET /items` - List all items
- `POST /items` - Add a new item

**Server 2 (port 8002)**
- `GET /items` - List all items
- `POST /items` - Add a new item
- `GET /backup` - View backup data
- `POST /backup/save` - Save current items to backup

## Quick Start

### 1. Create the shared volume

```bash
docker volume create fastapi-db
```

### 2. Build the images

```bash
docker build -t shopping-server1:v1 ./server1
docker build -t shopping-server2:v1 ./server2
```

### 3. Run the containers

```bash
# Server 1
docker run -d -p 8001:8000 --mount type=volume,source=fastapi-db,target=/app/db --name server1 shopping-server1:v1

# Server 2
docker run -d -p 8002:8000 --mount type=volume,source=fastapi-db,target=/app/db --mount type=bind,source=${PWD}/server2/data,target=/app/data --name server2 shopping-server2:v1
```

## Usage

```bash
# Get items
curl http://localhost:8001/items

# Add item
curl -X POST http://localhost:8001/items -H "Content-Type: application/json" -d '{"name": "Milk", "quantity": 2}'

# Create backup (server2 only)
curl -X POST http://localhost:8002/backup/save
```
