from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END


class State(TypedDict):
    messages: Annotated[list, add_messages]


def chatbot(state: State):
    print("\n\nChatbot Node: Received state:", state)
    return {"messages": ["Hi, This is a message from ChatBot Node"]}


def samplenode(state: State):
    print("\n\nSample Node: Received state:", state)
    return {"messages": ["Sample Message Appended"]}


graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("samplenode", samplenode)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "samplenode")
graph_builder.add_edge("samplenode", END)

# (START) -> chatbot -> samplenode -> (END)

graph = graph_builder.compile()
updated_state = graph.invoke(State({"messages": ["Hey there, my name is Ashraful Ahsan"]}))
print("\n\nUpdated State after graph invocation:", updated_state)

# state = { messages: ["Hey there"] }
# node runs: chatbot(state: ["Hey There"]) -> ["Hi, This is a message from ChatBot Node"]
# state = { "messages": ["Hey there", "Hi, This is a message from ChatBot Node"] }