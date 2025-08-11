from typing import TypedDict , List , NotRequired
from langgraph.graph import StateGraph
import math

class AgentState(TypedDict):
    name : str
    values : List[int]
    operation : str
    result : NotRequired[str]


def operation(state: AgentState) -> AgentState:
    """This function performs the operation on values"""
    match(state['operation']):
        case "+":
            state['result'] = f"Hi {state['name']}, your answer is : {sum(state['values'])}"
        case "*":
            state['result'] = f"Hi {state['name']}, your answer is : {math.prod(state['values'])}"    
    return state

graph = StateGraph(AgentState)
graph.add_node("Operation",operation)
graph.set_entry_point("Operation")
graph.set_finish_point("Operation")
app = graph.compile()

response = app.invoke({"name":"Jack Saparrow","values":[5,6,6],"operation":"*"})

print(response['result'])