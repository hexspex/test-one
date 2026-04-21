"""Utility helpers for TaskMan."""

from taskman.models import Task


def format_table(tasks: list[Task]) -> str:
    """Render tasks as a simple ASCII table."""
    if not tasks:
        return "(no tasks)"

    rows = [("ID", "Title", "Priority", "Status", "Tags")]
    for t in tasks:
        rows.append((
            str(t.id),
            t.title[:40],
            t.priority.value,
            t.status.value,
            ", ".join(t.tags) if t.tags else "-",
        ))

    col_widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    sep = "+-" + "-+-".join("-" * w for w in col_widths) + "-+"

    lines = [sep]
    for i, row in enumerate(rows):
        line = "| " + " | ".join(cell.ljust(col_widths[j]) for j, cell in enumerate(row)) + " |"
        lines.append(line)
        if i == 0:
            lines.append(sep)
    lines.append(sep)
    return "\n".join(lines)


def confirm_prompt(message: str) -> bool:
    """Ask the user for a yes/no confirmation."""
    try:
        answer = input(f"{message} [y/N] ").strip().lower()
        return answer in ("y", "yes")
    except (EOFError, KeyboardInterrupt):
        return False


def truncate(text: str, max_len: int = 50) -> str:
    """Truncate a string with ellipsis if needed."""
    return text if len(text) <= max_len else text[: max_len - 3] + "..."
