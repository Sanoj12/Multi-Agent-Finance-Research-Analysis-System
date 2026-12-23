from langgraph.graph import StateGraph,START,END
from src.graph.state import FinanceState


from src.graph.nodes import (fundamental_node,technical_node,route_node,report_generator_node)

from src.graph.edge import(
    router_query,get_route_map,router_after_fundamental
)
##create graph
builder = StateGraph(FinanceState)


##create node
builder.add_node("router",route_node)
builder.add_node("fundamental",fundamental_node)
builder.add_node("technical",technical_node)
builder.add_node("report",report_generator_node)

##connect nodes

builder.add_edge(START,"router")

#conditional edge
builder.add_conditional_edges(
    "router",
    router_query,
    get_route_map()
)

builder.add_conditional_edges(
    "fundamental",
    router_after_fundamental,
    {
        "technical": "technical",
        "report": "report"
    }
)

builder.add_edge("technical","report")

builder.add_edge("report", END)


graph = builder.compile()