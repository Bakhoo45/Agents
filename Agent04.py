from typing import TypedDict, NotRequired
from langgraph.graph import StateGraph, START, END

class Agentstate(TypedDict):
    number01 : int
    number02 : int
    operator01 : str
    answer01 : NotRequired[int]
    number03 : int
    number04 : int
    operator02 : str
    answer02 : NotRequired[int]

def router01(state: Agentstate) -> str:
    """Routes based on operator"""
    if state['operator01']=="+":
        return "addition"
    else:
        return "subtraction"

def add_node01(state: Agentstate) -> Agentstate:
    """Add two values"""
    state['answer01'] = state['number01'] + state['number02']
    return state   

def subtract_node01(state: Agentstate) -> Agentstate:
    """Subtract two values"""
    state['answer01'] = state['number01'] - state['number02']
    return state  

def router02(state: Agentstate) -> str:
    """Routes based on operator"""
    if state['operator02']=="+":
        return "addition"
    else:
        return "subtraction"

def add_node02(state: Agentstate) -> Agentstate:
    """Add two values"""
    state['answer02']= state['number03'] + state['number04']
    return state   

def subtract_node02(state: Agentstate) -> Agentstate:
    """Subtract two values"""
    state['answer02'] = state['number03'] - state['number04']
    return state  


graph = StateGraph(Agentstate)
graph.add_node("Add_01",add_node01)
graph.add_node("Add_02",add_node02)
graph.add_node("subtract_01",subtract_node01)
graph.add_node("subtract_02",subtract_node02)
graph.add_node("router_01", lambda state: state)
graph.add_node("router_02", lambda state: state)
graph.add_edge(START,"router_01")

graph.add_conditional_edges("router_01",router01,
                            {
                                "addition":"Add_01",
                                "subtraction":"subtract_01"
                            })

graph.add_edge("Add_01","router_02")
graph.add_edge("subtract_01","router_02")

graph.add_conditional_edges("router_02",router02,
                            {
                                "addition":"Add_02",
                                "subtraction":"subtract_02"
                            })

graph.add_edge("Add_02",END)
graph.add_edge("subtract_02",END)

app = graph.compile()


if __name__ == "__main__":
    result = app.invoke({
        "number01": 10,
        "number02": 5, 
        "operator01": "+",
        "number03": 3,
        "number04": 4,
        "operator02": "-"
    })

    print(result)
    
   