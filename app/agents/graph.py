
from langgraph.graph import StateGraph, START, END

from app.agents.state import AgentState

from app.agents.nodes import (
    classify_lead_node,
    route_lead,
    hot_lead_node,
    warm_lead_node,
    cold_lead_node,
    retrieve_knowledge_node,
    generate_followup_node
)


workflow = StateGraph(AgentState)


workflow.add_node(
    "classify_lead",
    classify_lead_node
)


workflow.add_node(
    "hot_lead",
    hot_lead_node
)


workflow.add_node(
    "warm_lead",
    warm_lead_node
)


workflow.add_node(
    "cold_lead",
    cold_lead_node
)


workflow.add_node(
    "retrieve_knowledge",
    retrieve_knowledge_node
)


workflow.add_node(
    "generate_followup",
    generate_followup_node
)


workflow.add_edge(
    START,
    "classify_lead"
)


workflow.add_conditional_edges(
    "classify_lead",
    route_lead,
    {
        "Hot": "hot_lead",
        "Warm": "warm_lead",
        "Cold": "cold_lead"
    }
)


workflow.add_edge(
    "hot_lead",
    "retrieve_knowledge"
)


workflow.add_edge(
    "warm_lead",
    "retrieve_knowledge"
)


workflow.add_edge(
    "cold_lead",
    "retrieve_knowledge"
)


workflow.add_edge(
    "retrieve_knowledge",
    "generate_followup"
)


workflow.add_edge(
    "generate_followup",
    END
)


sales_agent = workflow.compile()
