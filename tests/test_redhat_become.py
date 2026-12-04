import yaml
from pathlib import Path


def test_redhat_tasks_use_become():
    tasks_file = Path(__file__).parent.parent / "tasks" / "redhat-pre-install.yml"
    tasks = yaml.safe_load(tasks_file.read_text())
    privileged = {"Remove packages", "Add repo", "Install packages"}

    for task in tasks:
        if task.get("name") in privileged:
            assert task.get("become") is True, (
                f"Task '{task['name']}' must set become: true"
            )
