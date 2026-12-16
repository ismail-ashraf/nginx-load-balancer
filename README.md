# Nginx Load Balancer

A simple load balancing setup using **Nginx, FastAPI, and Docker Compose**.

This project demonstrates how Nginx works as a reverse proxy and distributes incoming HTTP requests across multiple FastAPI backend instances using the **Round Robin** load balancing algorithm.

## Architecture

```text
                Client
                  |
                  | HTTP Request
                  v
            Nginx (Port 80)
                  |
          Load Balancing
             (Round Robin)
              /       \
             /         \
            v           v
       FastAPI 1     FastAPI 2
        (app1)        (app2)
        :8000         :8000
```

Both FastAPI instances use the same Docker image but have different environment variables to identify which instance handles the request.

Only Nginx exposes a port to the host machine. The backend services communicate with Nginx through Docker Compose's internal network.

## Technologies

- **Python 3.12** – Backend application.
- **FastAPI** – HTTP API framework.
- **Uvicorn** – ASGI server.
- **Nginx** – Reverse proxy and load balancer.
- **Docker** – Containerization.
- **Docker Compose** – Multi-container orchestration.
- **uv** – Python dependency management.

## Project Structure

```text
nginx-load-balancer/
├── nginx/
│   └── default.conf
├── src/
│   └── nginx_load_balancer/
│       ├── __init__.py
│       └── main.py
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

## How It Works

1. The client sends an HTTP request to Nginx on port `80`.
2. Nginx receives the request and forwards it to the configured upstream group.
3. The upstream group contains two FastAPI instances: `app1` and `app2`.
4. Nginx distributes requests between the available backend servers using Round Robin by default.
5. The selected FastAPI instance processes the request and returns a response through Nginx to the client.

## Getting Started

### Prerequisites

Make sure you have the following installed:

- [Docker Engine](https://docs.docker.com/engine/install/)
- [Docker Compose](https://docs.docker.com/compose/install/)

### 1. Clone the repository

```bash
git clone git@github.com:ismail-ashraf/nginx-load-balancer.git
cd nginx-load-balancer
```

Alternatively, clone using HTTPS:

```bash
git clone https://github.com/ismail-ashraf/nginx-load-balancer.git
```

### 2. Build and start the containers

```bash
docker compose up --build -d
```

This command builds the FastAPI image and starts all three services:

- `app1`
- `app2`
- `nginx`

### 3. Check running containers

```bash
docker compose ps
```

All three services should be running.

### 4. Send a request

```bash
curl http://localhost/
```

Example response:

```json
{
  "server": "app1",
  "message": "Hello from app1"
}
```

Another request may return:

```json
{
  "server": "app2",
  "message": "Hello from app2"
}
```

The response identifies which backend instance handled the request.

### 5. Test multiple requests

```bash
for i in {1..10}; do
    curl -s http://localhost/
    echo
done
```

This allows you to observe how Nginx distributes requests between the backend instances.

## Nginx Configuration

The load balancing configuration is located in:

`nginx/default.conf`

```nginx
upstream fastapi_servers {
    server app1:8000;
    server app2:8000;
}

server {
    listen 80;

    location / {
        proxy_pass http://fastapi_servers;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

Nginx uses Round Robin by default when multiple servers are configured in an upstream group without specifying another load balancing method.

## Useful Commands

**Stop and remove the containers:**

```bash
docker compose down
```

**View service logs:**

```bash
docker compose logs -f
```

**View Nginx logs:**

```bash
docker compose logs -f nginx
```

**Restart the services:**

```bash
docker compose restart
```

## Learning Objectives

This project provides practical experience with:

- Understanding reverse proxies and load balancers.
- Configuring Nginx upstream servers.
- Understanding Round Robin load balancing.
- Running multiple instances of the same FastAPI application.
- Containerizing Python applications with Docker.
- Connecting containers through Docker Compose networking.
- Managing service communication without exposing backend ports publicly.

## Author

**Ismail Ashraf**

- [GitHub](https://github.com/ismail-ashraf)
- [LinkedIn](https://www.linkedin.com/in/iismmail/)
