#  Docker Dashboard

A lightweight, automated dashboard for Homelabs built with **FastAPI** and **Tailwind CSS**. The application scans the server's Docker socket in real-time to discover and dynamically render active services based on their labels.

## Features
- **Active Service Discovery:** Reads directly from `/var/run/docker.sock` to list containers.
- **Label-based Filtering:** Only displays containers that explicitly have the activation label.
- **Smart Links:** If a container doesn't expose a public URL, the dashboard renders it as a static card (no link) to ensure a smooth user experience.
- **Modern UI:** Sleek, responsive dark mode interface using Tailwind CSS and interactive hover effects.
- **Fully Dockerized:** Ready to deploy in seconds alongside the rest of your services.

## Container config
To make a container appear on the dashboard, you must add the following `labels` to its configuration or `docker-compose.yml`:

```yaml
labels:
  - "dashboard.enable=true"
  - "dashboard.icon=🚀"                  # add any emoji you want
  - "dashboard.url=http://your-ip:port"   # optional -> if omitted then the card will be static
```

##  Quick deployment
1. Clone this repository to your server:
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

2. Spin up the container using Docker Compose:
```bash
docker compose up -d --build
```

3. Access your new control panel at `http://<your-server-ip>:345`

## 🧠 Motivation
To be honest, I started this project because one afternoon I stopped to think, and saw that I've only vibecoded and never really made myself a decent project, so here we are. I'll probably update it from time to time if I feel like it.

I'm a noobie at this, so if you're reading this and you're a pro, please don't judge me, go easy on me, and if you have any suggestions, feel free to share them. Thanks.