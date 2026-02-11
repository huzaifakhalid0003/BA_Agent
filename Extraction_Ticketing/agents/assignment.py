def assign_resource(state):
    project = state["project"]
    resources = state["resources"]

    required = set(project["requirements"])
    available = [r for r in resources if r["availability"]]

    if not available:
        project["assigned_resource"] = None
        project["status"] = "WAITING_FOR_RESOURCE"
        return state

    best = max(
        available,
        key=lambda r: len(required.intersection(set(r["skills"])))
    )

    best["availability"] = False
    best["current_project"] = project["title"]

    project["assigned_resource"] = best["name"]
    project["status"] = "ASSIGNED"

    return state
