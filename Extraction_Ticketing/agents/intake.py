def extract_project_info(state):
    text = state["project_text"]

    # Gemini call will go here later
    project = {
        "title": "Website Redesign",
        "description": "UI revamp, backend changes, payment integration",
        "requirements": ["UI/UX", "Backend", "Payments"],
        "deadline": "2026-04-10"
    }

    state["project"] = project
    return state
