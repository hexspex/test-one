# TaskMan Docs

## Architecture

TaskMan is split into three layers:

- **models.py** — pure data: `Task`, `Priority`, `Status` (no I/O)
- **storage.py** — persistence: reads/writes `data/tasks.json`
- **cli.py** — user interface: parses args, calls storage, prints output

This separation makes it easy to swap the storage backend (e.g. SQLite) without touching the CLI.

## Adding a New Command

1. Add a sub-parser in `cli.py → build_parser()`
2. Handle the command in the `run()` function
3. Add a test in `tests/`

## Data Format

Tasks are stored as a JSON file:

```json
{
  "next_id": 3,
  "tasks": [
    {
      "id": 1,
      "title": "Example task",
      "description": "",
      "priority": "medium",
      "status": "todo",
      "tags": ["example"],
      "created_at": "2024-01-15T10:30:00"
    }
  ]
}
```
