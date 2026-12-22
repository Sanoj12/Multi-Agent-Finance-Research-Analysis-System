from langgraph.graph import StateGraph,START,END
from src.graph.state import FinanceState


from src.graph.nodes import (fundamental_node,technical_node)


##create graph
builder = StateGraph(FinanceState)


##create node
builder.add_node("fundamental",fundamental_node)
builder.add_node("technical",technical_node)

##connect nodes

builder.add_edge(START,fun)
