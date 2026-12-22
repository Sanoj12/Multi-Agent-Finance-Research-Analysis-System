from langgraph.graph import END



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