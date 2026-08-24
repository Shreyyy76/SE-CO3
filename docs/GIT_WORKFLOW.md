# Git Workflow

Recommended simple strategy:

main
  |
development
  |
feature/dashboard

Use `main` for stable code, `development` for integration, and `feature/*` branches for individual features.

Example meaningful commits:

1. `feat: initial safety monitoring platform`
2. `feat: add safety dashboard`
3. `feat: add simulated sensor alerts`
4. `docs: add architecture and deployment notes`

Useful commands:

```bash
git status
git add .
git commit -m "message"
git branch
git switch development
git switch -c feature/dashboard
git merge feature/dashboard
git log --oneline --graph --all
git remote -v
git push
```
