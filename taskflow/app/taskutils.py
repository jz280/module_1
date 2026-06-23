ALLOWED_PRIORITIES = {"low", "medium", "high"}

class InvalidTaskError(ValueError):
    """Raised when a task record is missing required fields."""


def parse_task(record: dict) -> dict:
    """Normalize a raw task record; raise InvalidTaskError on bad input."""
    title = record.get("title", "").strip()
    if not title:
        raise InvalidTaskError("Task 'title' is required")
    if len(title) > 200:
        raise InvalidTaskError(f"Task 'title' too long ({len(title)} > 200)")

    priority = record.get("priority", "medium").strip().lower()
    if priority not in ALLOWED_PRIORITIES:
        priority = "medium"

    return {"title": title, "priority": priority, "done": False}


def priority_score(priority: str) -> int:
    """Return a numeric weight for sorting tasks by priority."""
    weights = {"low": 1, "medium": 2, "high": 3}
    return weights.get(priority, 0)


def sort_tasks(tasks: list[dict]) -> list[dict]:
    """Return tasks ordered by priority, highest first."""
    return sorted(tasks, key=lambda t: priority_score(t["priority"]), reverse=True)


def high_priority_titles(tasks: list[dict]) -> list[str]:
    """Return titles for tasks with high priority, preserving order."""
    return [t["title"] for t in tasks if t["priority"] == "high"]


def add_tag(tag, tags=None):
    """Add a tag to a list, avoiding mutable-default sharing."""
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


class Task:
    def __init__(self, title: str, priority: str = "medium"):
        self.title = title
        self.priority = priority
        self.done = False

    def complete(self) -> None:
        self.done = True

    def __repr__(self) -> str:
        return f"Task(title={self.title!r}, priority={self.priority!r}, done={self.done})"

    @classmethod
    def from_dict(cls, record):
        task_data = parse_task(record)
        return cls(task_data["title"], priority=task_data["priority"])


if __name__ == "__main__":
    print(parse_task({"title": " Ship release ", "priority": "HIGH"}))
    print(priority_score("high"))

    t = Task("Ship release", "high")
    print(t)
    t.complete()
    print(t)
