# Deployment Guide for Debian System

## Prerequisites
1. A Debian-based server (Debian 10/11, Ubuntu 20.04/22.04).
2. Root or sudo access.
3. Git installed.

## Step 1: Install Docker & Docker Compose

Update the package index:
```bash
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg
```

Add Docker's official GPG key:
```bash
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/debian/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg
```

Set up the repository:
```bash
echo \
  "deb [arch="$(dpkg --print-architecture)" signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/debian \
  "$(. /etc/os-release && echo "$VERSION_CODENAME")" stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

Install Docker Engine:
```bash
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Verify installation:
```bash
sudo docker run hello-world
```

## Step 2: Clone the Repository

```bash
cd /opt
sudo git clone https://github.com/your-repo/GlobalTrade.git
cd GlobalTrade
```

## Step 3: Configure Environment

Create a `.env` file (or rename the example):
```bash
cp .env.example .env
nano .env
```
Ensure `POSTGRES_SERVER` is set to `db` (the service name in docker-compose) if running via Docker.

## Step 4: Build and Run

```bash
sudo docker compose up -d --build
```

This command will:
1. Pull the PostgreSQL image.
2. Build the Python backend image.
3. Start the database.
4. Run database migrations (`alembic upgrade head`).
5. Start the Gunicorn server on port 8000.

## Step 5: Verify Deployment

Check if containers are running:
```bash
sudo docker compose ps
```

View logs if needed:
```bash
sudo docker compose logs -f web
```

Access the API documentation at `http://<YOUR_SERVER_IP>:8000/docs`.

## Step 6: (Optional) Nginx Reverse Proxy

Install Nginx:
```bash
sudo apt-get install -y nginx
```

Create a config file:
```bash
sudo nano /etc/nginx/sites-available/gts
```

Add the following content:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable the site:
```bash
sudo ln -s /etc/nginx/sites-available/gts /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

Now your API is accessible at `http://your-domain.com`.
