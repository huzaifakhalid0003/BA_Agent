from graph import build_graph
from data.resources import load_dummy_resources

if __name__ == "__main__":
    app = build_graph()

    state = {
        "project_text": """
        Project: Website Redesign
        Details: UI revamp, backend refactor, payment integration
        Deadline: 2026-04-10
        """,
        "resources": load_dummy_resources()
    }

    result = app.invoke(state)

    print("\nFINAL OUTPUT\n")
    print(result)
