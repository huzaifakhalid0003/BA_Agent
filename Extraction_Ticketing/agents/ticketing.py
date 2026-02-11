import uuid
from datetime import datetime

def raise_ticket(state):
    project = state["project"]

    ticket = {
        "ticket_id": f"TICKET-{uuid.uuid4().hex[:8]}",
        "title": project["title"],
        "description": project["description"],
        "status": "NEW",
        "complexity": project["complexity_score"],
        "created_at": datetime.now().isoformat()
    }

    state["ticket"] = ticket
    project["status"] = "TICKET_RAISED"

    return state
