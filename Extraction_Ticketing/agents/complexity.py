import datetime

def compute_complexity(state):
    project = state["project"]

    deadline = datetime.datetime.strptime(project["deadline"], "%Y-%m-%d")
    weeks = max(1, (deadline - datetime.datetime.today()).days // 7)

    complexity = len(project["requirements"]) + weeks
    project["complexity_score"] = complexity

    return state
