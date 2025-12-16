# Week 9 Docker Test - FastAPI Servers with Volumes

## Overview

In this test, you will build two FastAPI servers, containerize them with Docker, and work with Docker volumes and bind mounts. You will demonstrate your understanding of:

- Creating Dockerfiles for Python/FastAPI applications
- Building Docker images
- Using `.dockerignore` to exclude development files
- Working with named volumes and seeding them with data
- Working with bind mounts
- Running containers with mounted storage

---

## Project Structure

Create the following file structure:

```
week9_docker/
├── server1/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── main.py
│   ├── requirements.txt
│   └── db/
│       └── shopping_list.json    # Development only - ignored in Docker
├── server2/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── main.py
│   ├── requirements.txt
│   ├── db/
│   │   └── shopping_list.json    # Development only - ignored in Docker
│   └── data/
│       └── backup_shopping_list.json    # Development only - bind mounted in Docker
├── docker_commands.md
└── seed_data.tar                 # Provided - use to seed the volume
```

---

## Development vs Deployment Mode

| Mode | Database Location | Description |
|------|-------------------|-------------|
| **Development** | `./db/shopping_list.json` (local file) | Used when running locally with `uvicorn` |
| **Deployment** | `/app/db/shopping_list.json` (mounted volume) | Used when running in Docker container |

The `db/` folder is used during local development but should be **excluded from the Docker image** using `.dockerignore`. In deployment, a Docker volume will be mounted to `/app/db/` to provide the database.

---

## Part 1: Server 1 - Basic Shopping List API (30 points)

### Requirements

Create a FastAPI server with the following specifications:

#### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/items` | Returns all items in the shopping list |
| POST | `/items` | Adds a new item to the shopping list |

#### Data Storage

- **Development**: The server reads/writes to `./db/shopping_list.json` (local file)
- **Deployment**: The server reads/writes to `/app/db/shopping_list.json` (mounted volume)

#### Item Schema

```json
{
  "id": 1,
  "name": "Milk",
  "quantity": 2
}
```

### Tasks

1. **Create `server1/db/shopping_list.json`** (2 points)
   - Initialize with an empty array: `[]`
   - This is your development database

2. **Create `server1/.dockerignore`** (3 points)
   - Exclude the `db/` folder from the Docker image
   - The database will be provided via volume mount in deployment

3. **Create `server1/main.py`** (10 points)
   - Implement the FastAPI application with both endpoints
   - The `GET /items` endpoint should return all items as a list
   - The `POST /items` endpoint should accept `name` and `quantity`, auto-generate an `id`, and add the item
   - Handle the case where the JSON file doesn't exist (create it with an empty list)

4. **Create `server1/requirements.txt`** (3 points)
   - Include all necessary dependencies

5. **Create `server1/Dockerfile`** (7 points)
   - Use an appropriate Python base image
   - Set up the working directory
   - Install dependencies
   - Copy application code
   - Expose the correct port
   - Set the command to run the FastAPI server

6. **Build, Seed Volume, and Run** (5 points)
   - Create a named volume called `fastapi-db`
   - Seed the volume with the provided `seed_data.tar` file using Docker Desktop
   - Build the image with tag `shopping-server1:v1`
   - Run the container with the volume mounted to `/app/db`

---

## Part 2: Server 2 - Extended Shopping List API with Bind Mount (30 points)

### Requirements

Create a second FastAPI server with the following specifications:

#### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/items` | Returns all items from the volume storage |
| POST | `/items` | Adds a new item to the volume storage |
| GET | `/backup` | Returns all items from the bind mount storage (`data/backup_shopping_list.json`) |
| POST | `/backup/save` | Saves current items from volume to bind mount |

#### Data Storage

- **Development**: `./db/shopping_list.json` (local file for main storage)
- **Development**: `./data/backup_shopping_list.json` (local file for backup storage)
- **Deployment - Volume**: `/app/db/shopping_list.json` (same `fastapi-db` volume as Server 1)
- **Deployment - Bind Mount**: `/app/data/backup_shopping_list.json` (bind mount from `./data/` on host)

### Tasks

1. **Create `server2/db/shopping_list.json`** (2 points)
   - Initialize with an empty array: `[]`
   - This is your development database

2. **Create `server2/.dockerignore`** (3 points)
   - Exclude the `db/` folder from the Docker image
   - Exclude the `data/` folder from the Docker image
   - Both will be provided via mounts in deployment

3. **Create `server2/data/backup_shopping_list.json`** (2 points)
   - Initialize with an empty array: `[]`
   - This file will be used for backup storage (bind mounted in deployment)

4. **Create `server2/main.py`** (10 points)
   - Implement all four endpoints
   - The `/backup` endpoint reads from `data/backup_shopping_list.json`
   - The `/backup/save` endpoint copies data from `db/shopping_list.json` to `data/backup_shopping_list.json`
   - Include proper error handling

5. **Create `server2/requirements.txt`** (3 points)
   - Include all necessary dependencies

6. **Create `server2/Dockerfile`** (5 points)
   - Similar to Server 1's Dockerfile
   - Ensure both mount points are accessible

7. **Build and Run** (5 points)
   - Build the image with tag `shopping-server2:v1`
   - Run the container with:
     - The same `fastapi-db` volume mounted to `/app/db`
     - A bind mount from `./server2/data` to `/app/data`

---

## Submission Requirements

1. Initialize `week9_docker/` as a Git repository
2. Fill out the `docker_commands.md` file with all required Docker commands
3. Commit and push your work to your repository

---

## Grading Rubric

| Component | Points |
|-----------|--------|
| Server 1 Implementation | 30 |
| Server 2 Implementation | 30 |
| **Total** | **60** |

---

Good luck!
