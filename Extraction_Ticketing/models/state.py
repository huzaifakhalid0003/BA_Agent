from typing import Dict, List, Optional, Any

class BAState(dict):
    """
    Shared state passed across LangGraph nodes
    """
    project_text: str
    project: Dict[str, Any]
    resources: List[Dict[str, Any]]
    ticket: Optional[Dict[str, Any]]
