
import task_manager


def test_add_task():
    tasks = []
    task = task_manager.add_task(
        tasks, "Study Python"
    )

    assert task["title"] == "Study Python"
    assert task["status"] == "pending"
    assert len(tasks) == 1


def test_complete_task():
    tasks = []
    task = task_manager.add_task(
        tasks, "Complete assignment"
    )

    result = task_manager.complete_task(
        tasks, task["id"]
    )

    assert result is True
    assert tasks[0]["status"] == "completed"


def test_delete_task():
    tasks = []
    task = task_manager.add_task(
        tasks, "Delete me"
    )

    result = task_manager.delete_task(
        tasks, task["id"]
    )

    assert result is True
    assert len(tasks) == 0


def test_filter_by_status():
    tasks = [
        {"id": 1, "title": "Task 1",
         "status": "pending", "due_date": None},
        {"id": 2, "title": "Task 2",
         "status": "completed", "due_date": None}
    ]

    result = task_manager.list_tasks(
        tasks, status="completed"
    )

    assert len(result) == 1
    assert result[0]["id"] == 2


def test_filter_by_due_date():
    tasks = [
        {"id": 1, "title": "Task 1",
         "status": "pending", "due_date": "2026-12-10"},
        {"id": 2, "title": "Task 2",
         "status": "pending", "due_date": "2026-12-25"}
    ]

    result = task_manager.list_tasks(
        tasks, due_before="2026-12-15"
    )

    assert len(result) == 1
    assert result[0]["id"] == 1
