from langgraph.graph import END

from src.graph.state import FinanceState

##condtion function

def router_query(state):

    route = state.get("route","none")

    if route == "both":
        return ["fundamental","technical"]


    if route in ["fundamental","technical"]:
        return route
    

    return None


def get_route_map():

    return{
        "fundamental":"fundamental",
        "technical":"technical",
        "none":END
    }

def router_after_fundamental(state:FinanceState):

    if state.get("route") == "both":

        return "technical"

    return "report"