from langgraph.graph import StateGraph
from typing import TypedDict, List, NotRequired

class Agentstate(TypedDict):
    name : str
    age : int
    skills : List[str]
    result : NotRequired[str]

def first_node(state: Agentstate) -> Agentstate:
    """This node greets the user"""
    state['result'] = f"Hi {state['name']}, welcome to the system!"
    return state   

def second_node(state: Agentstate) -> Agentstate:
    """This node tells about the age"""
    if 'result' in state:
        state['result'] += f" You are {state['age']} years old."
    else:
        state['result'] = f" You are {state['age']} years old."
    return state

def third_node(state: Agentstate) -> Agentstate:
    """This node tells about the skills"""
    skills = state['skills']
    if len(skills) == 1:
        skills_str = skills[0]
    elif len(skills) == 2:
        skills_str = f"{skills[0]} and {skills[1]}"
    else:
        skills_str = ", ".join(skills[:-1]) + f" and {skills[-1]}"
    
    if 'result' in state:
        state['result'] += f" You have skills in {skills_str}"
    else:
        state['result'] = f" You have skills in {skills_str}"
    return state

graph = StateGraph(Agentstate)
graph.add_node("Greet",first_node)
graph.add_node("Age",second_node)
graph.add_node("Skills",third_node)
graph.add_edge("Greet","Age")
graph.add_edge("Age","Skills")
graph.set_entry_point("Greet")
graph.set_finish_point("Skills")

app = graph.compile()

if __name__ == "__main__":
   result = app.invoke({
        "name": "Alice",
        "age": 25,
        "skills": ["Python", "LangGraph", "AI"]
    })
   print(result['result'])