from src.graph.nodes import (fundamental_node,technical_node)


state={
    "user_query":"What was TCS closing price last month?",
    "ticker":""
}

fundamental_result = fundamental_node(state)
print("fundamental_result:",fundamental_result)



technical_result = technical_node(state)

print("technical_result:",technical_result)