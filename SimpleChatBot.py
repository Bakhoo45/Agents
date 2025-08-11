from langchain_core.messages import HumanMessage, AIMessage
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph , END , START
from typing import TypedDict, List , Union
from dotenv import load_dotenv

load_dotenv()

class Chatstate(TypedDict):
    messages : List[Union[HumanMessage,AIMessage]]


llm = ChatGroq(model="openai/gpt-oss-20b") 

def process(state: Chatstate)-> Chatstate:
    """This node uses the llm"""
    if len(state["messages"]) >5:
        state["messages"].pop(0)
    response = llm.invoke(state["messages"])
    state["messages"].append(AIMessage(content=response.content))
    
    print(f"\nAi message: {response.content}")
    return state

graph = StateGraph(Chatstate)
graph.add_node("LLM",process)
graph.add_edge(START,"LLM")
graph.add_edge("LLM",END)
agent = graph.compile()


conservation_history = []

user_input = input("Enter: ")

while user_input != "exit":
    conservation_history.append(HumanMessage(content=user_input))
    result = agent.invoke({"messages": conservation_history})
    conservation_history = result['messages']
    user_input = input("Enter: ")

with open("data.txt","w") as file:
    print("Your Chat History:")
    for message in conservation_history:
        if isinstance(message, HumanMessage):
            file.write(f"User :{message.content}\n")
        elif isinstance(message,AIMessage):
            file.write(f"AI :  {message.content}\n\n")      
    file.write("End of Conservation")
print("Chat is saved to data.txt")            
