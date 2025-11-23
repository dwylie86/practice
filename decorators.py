task_registry = {}


def task(name, category="general", priority=5):
    """
    Register a task with metadata
    - name: task identifier
    - category: type of task (e.g., "morning", "work", "evening")
    - priority: lower numbers run first (1 = highest priority)
    """
    def decorator(func):
        func.category = category
        func.priority = priority
        return func
    return decorator


def run_all_tasks():
    """
    Run all registered tasks sorted by priority
    Print the task name, category, and result
    """
    functions = [wake_up, check_email, code_review, exercise]
    sorted_funcs = sorted(functions, key=lambda f: f.priority)
    return sorted_funcs


# Test tasks
@task("wake_up", category="morning", priority=1)
def wake_up():
    return "Waking up and making coffee"


@task("check_email", category="morning", priority=2)
def check_email():
    return "Checking emails"


@task("code_review", category="work", priority=3)
def code_review():
    return "Reviewing pull requests"


@task("exercise", category="evening", priority=4)
def exercise():
    return "Going for a run"


# Test
print("Registry:", task_registry)
print("\n--- Running All Tasks ---")
run_all_tasks()
