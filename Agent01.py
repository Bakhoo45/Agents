from typing import TypedDict
from langgraph.graph import StateGraph

class Agentstate(TypedDict):
    name: str


def congrats(state: Agentstate) -> Agentstate:
    """ This function congrats the user on Learning langgragh"""
    return {"name": f"{state['name']}, you are doing an amazing job learning langgraph"}

graph = StateGraph(Agentstate)
graph.add_node("congrats", congrats)
graph.set_entry_point("congrats")
graph.set_finish_point("congrats")


app = graph.compile()

if __name__ == "__main__":
    result = app.invoke({"name": "BOB"})
    print(result["name"])