# Smart Construction Site Safety Monitoring System

A simple academic demo for Git & Docker. It simulates wearable, camera, equipment and environmental sensor data and shows safety alerts on a web dashboard.

## Run with Docker

```bash
docker compose up --build
```

Open: http://localhost:8000

## Stop

```bash
docker compose down
```

## Git demo

```bash
git init
git add .
git commit -m "feat: initial safety monitoring platform"

git branch development
git switch development

git switch -c feature/dashboard
git add .
git commit -m "feat: add safety dashboard"

git switch development
git merge feature/dashboard

git switch main
git merge development
git log --oneline --graph --all
```

If GitHub is required:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/smart-construction-safety.git
git push -u origin main
git push -u origin development
```
