import datetime

def create_sprints(state):
    project = state["project"]

    start = datetime.datetime.today()
    deadline = datetime.datetime.strptime(project["deadline"], "%Y-%m-%d")
    weeks = max(1, (deadline - start).days // 7)

    sprints = []
    for i in range(weeks):
        sprints.append({
            "sprint": i + 1,
            "start": (start + datetime.timedelta(weeks=i)).strftime("%Y-%m-%d"),
            "end": (start + datetime.timedelta(weeks=i, days=6)).strftime("%Y-%m-%d"),
            "tasks": project["requirements"]
        })

    project["sprints"] = sprints
    return state
