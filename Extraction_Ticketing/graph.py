from langgraph.graph import StateGraph

from models.state import BAState
from agents.intake import extract_project_info
from agents.complexity import compute_complexity
from agents.ticketing import raise_ticket
from agents.assignment import assign_resource
from agents.sprint_planner import create_sprints

def build_graph():
    graph = StateGraph(BAState)

    graph.add_node("intake", extract_project_info)
    graph.add_node("complexity", compute_complexity)
    graph.add_node("ticket", raise_ticket)
    graph.add_node("assignment", assign_resource)
    graph.add_node("sprints", create_sprints)

    graph.set_entry_point("intake")

    graph.add_edge("intake", "complexity")
    graph.add_edge("complexity", "ticket")
    graph.add_edge("ticket", "assignment")
    graph.add_edge("assignment", "sprints")

    graph.set_finish_point("sprints")

    return graph.compile()
