# Docker Commands

Fill in the Docker commands you used to complete the test.

## Volume

### Create the volume

```bash
docker volume create fastapi-db
```

### Seed the volume (via Docker Desktop)

```bash
# Using Docker Desktop:
# 1. Open Docker Desktop
# 2. Go to Volumes
# 3. Select fastapi-db
# 4. Click "Import" and select seed_data.tar

# Alternatively, via CLI:
docker run --rm -v fastapi-db:/data -v ${PWD}:/backup alpine tar -xvf /backup/seed_data.tar -C /data
```

## Server 1

### Build the image

```bash
docker build -t shopping-server1:v1 ./server1
```

### Run the container

```bash
docker run -d -p 8001:8000 --mount type=volume,source=fastapi-db,target=/app/db --name server1 shopping-server1:v1
```

## Server 2

### Build the image

```bash
docker build -t shopping-server2:v1 ./server2
```

### Run the container

```bash
docker run -d -p 8002:8000 --mount type=volume,source=fastapi-db,target=/app/db --mount type=bind,source=${PWD}/server2/data,target=/app/data --name server2 shopping-server2:v1
```
