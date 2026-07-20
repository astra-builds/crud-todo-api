# CRUD API Build Instructions - Python/FastAPI Lane

**GitHub Repository:** https://github.com/astra-builds/crud-todo-api

## Overview
Build a complete CRUD API for a to-do list using Python 3.10+ and FastAPI. The API will have Swagger UI built-in at `/docs`. Complete all 6 stages in order, committing after each stage.

---

## Stage 0 — Hello, Server (~30 min)

### Tasks
- [ ] Install Python 3.10+ and FastAPI (`pip install fastapi uvicorn`)
- [ ] Create `main.py` with a basic FastAPI server
- [ ] Run server on `localhost:8000`
- [ ] Verify with `curl -i http://localhost:8000/`

### Checkpoint
```bash
curl -i http://localhost:8000/
# Returns 200 OK with hello message
```

### Commit
```bash
git commit -m "Stage 0: hello server"
```

---

## Stage 1 — Root & Health Endpoints (~45 min)

### Tasks
- [ ] Add `GET /` returning:
  ```json
  { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }
  ```
- [ ] Add `GET /health` returning:
  ```json
  { "status": "ok" }
  ```

### Checkpoint
```bash
curl -i http://localhost:8000/
curl -i http://localhost:8000/health
# Both return JSON
```

### Commit
```bash
git commit -m "Stage 1: root and health endpoints"
```

---

## Stage 2 — Read Endpoints (~1 hour)

### Tasks
- [ ] Create in-memory task list with 3 example tasks:
  ```python
  tasks = [
      {"id": 1, "title": "Learn FastAPI", "done": False},
      {"id": 2, "title": "Build CRUD API", "done": False},
      {"id": 3, "title": "Deploy to GitHub", "done": True}
  ]
  ```
- [ ] Add `GET /tasks` — returns all tasks
- [ ] Add `GET /tasks/{id}` — returns single task
- [ ] Return 404 with `{ "error": "Task {id} not found" }` for missing tasks

### Checkpoint
```bash
curl -i http://localhost:8000/tasks/1    # 200 + task
curl -i http://localhost:8000/tasks/99   # 404 + error JSON
```

### Commit
```bash
git commit -m "Stage 2: read endpoints with 404"
```

---

## Stage 3 — Create Endpoint (~1 hour)

### Tasks
- [ ] Add `POST /tasks` accepting `{ "title": "string" }`
- [ ] Auto-assign next available `id`, set `done: false`
- [ ] Return created task with status **201 Created**
- [ ] Validate: missing/empty title → **400 Bad Request** with error JSON

### Checkpoint
```bash
curl -i -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy milk"}'
# Returns 201 + new task

curl -i -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{}'
# Returns 400
```

### Commit
```bash
git commit -m "Stage 3: create with validation"
```

---

## Stage 4 — Update & Delete (~1 hour)

### Tasks
- [ ] Add `PUT /tasks/{id}` — replace title and/or done
  - Unknown id → 404
  - Invalid body → 400
  - Returns updated task (200)
- [ ] Add `DELETE /tasks/{id}` — remove task
  - Unknown id → 404
  - Returns **204 No Content** (empty body)

### Checkpoint
```bash
# Full CRUD cycle via curl
curl -i -X POST ... -d '{"title":"Test"}'     # 201
curl -i -X PUT ... -d '{"done":true}'         # 200
curl -i -X DELETE ...                         # 204
curl -i http://localhost:8000/tasks           # Verify deleted
```

### Commit
```bash
git commit -m "Stage 4: full CRUD"
```

---

## Stage 5 — Swagger UI (~1–1.5 hours)

### Tasks
- [ ] Open `http://localhost:8000/docs` (built-in with FastAPI)
- [ ] Add docstrings/descriptions to each endpoint using `summary` and `description` parameters
- [ ] Test full CRUD cycle using Swagger UI "Try it out" buttons
- [ ] Take screenshot of Swagger UI for README

### Checkpoint
- `/docs` shows all 5 endpoints with descriptions
- "Try it out" works for Create, Read, Update, Delete

### Commit
```bash
git commit -m "Stage 5: Swagger UI"
```

---

## Stage 6 — Publish to GitHub (~1 hour)

### Tasks
- [ ] Create public GitHub repo: `astra-builds/crud-todo-api`
- [ ] Push all commits (minimum 6 stage commits)
- [ ] Write `README.md` with:
  - Project description
  - Install & run command (single command)
  - Table of all endpoints
  - One `curl -i` output example
  - Swagger UI screenshot
- [ ] Verify a stranger could run it in <5 minutes

### Checkpoint
- Public repo with complete history
- README enables quick start

### Commit
```bash
git commit -m "Stage 6: publish and docs"
git push origin main
```

---

## Optional Extras (Bonus)

| Feature | Endpoint | Description |
|---------|----------|-------------|
| Filter by done | `GET /tasks?done=true` | Query parameter filtering |
| Search | `GET /tasks?search=milk` | Title contains keyword |
| Statistics | `GET /stats` | `{ "total": 7, "done": 3, "open": 4 }` |
| Reset | `POST /reset` | Restore 3 example tasks |
| Mortality test | — | Restart server, observe data loss, document in README |

### Commit (if any)
```bash
git commit -m "Extras: <what you added>"
```

---

## Quick Reference: All Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | API info |
| GET | `/health` | Health check |
| GET | `/tasks` | List all tasks |
| GET | `/tasks/{id}` | Get single task |
| POST | `/tasks` | Create task (201) |
| PUT | `/tasks/{id}` | Update task |
| DELETE | `/tasks/{id}` | Delete task (204) |
| GET | `/docs` | Swagger UI |

---

## Run Command
```bash
uvicorn main:app --reload --port 8000
```

---

## Notes
- Use Pydantic models for request/response validation
- Keep tasks in memory (list) — no database needed
- Status codes matter: 200, 201, 204, 400, 404
- Commit after EVERY stage — minimum 6 commits required