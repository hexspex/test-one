# TaskMan 📋

A simple command-line task manager — built to practice **git & GitHub workflows**.

## Setup

```bash
pip install -e .
```

## Usage

```bash
# Add tasks
taskman add "Write unit tests" -p high -t dev testing
taskman add "Buy groceries" -p low -t personal

# List all tasks
taskman list

# Filter by status or tag
taskman list --status todo
taskman list --tag dev

# Show details
taskman show 1

# Update status
taskman update 1 in_progress
taskman update 1 done

# Delete a task
taskman delete 2
```

## Run Tests

```bash
pip install pytest
pytest
```

## Project Structure

```
taskman/
├── taskman/          # Main package
│   ├── __init__.py
│   ├── cli.py        # CLI entry point
│   ├── models.py     # Task data model
│   ├── storage.py    # JSON persistence layer
│   └── utils.py      # Helpers (formatting, prompts)
├── tests/            # Test suite
│   ├── test_models.py
│   ├── test_storage.py
│   └── test_utils.py
├── data/             # Runtime data (gitignored)
├── docs/             # Documentation
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Git Practice Ideas

- Create a branch per feature (e.g. `feature/add-due-dates`)
- Practice merge conflicts by editing the same file on two branches
- Use `git log --oneline` to see your commit history
- Tag a release: `git tag v0.1.0`
- Open a Pull Request on GitHub to practice the PR workflow
