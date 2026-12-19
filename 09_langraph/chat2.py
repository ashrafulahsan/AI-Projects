from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Optional, Literal
from langgraph.graph import StateGraph, START, END
from openai import OpenAI

load_dotenv()

client = OpenAI()

class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]

def chatbot(state: State):
    print("\n\nChatbot Node: Received state:", state)
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": state.get("user_query")
            }
        ]
    )

    state["llm_output"] = response.choices[0].message.content
    return state

def evalaute_response(state: State) -> Literal["chatbot_gemini", "endnode"]:
    print("\n\nEvaluate Response Node: Received state:", state)
    if False:
        return "endnode"

    return "chatbot_gemini"

def chatbot_gemini(state: State):
    print("\n\nChatbot Gemini Node: Received state:", state)
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": state.get("user_query")
            }
        ]
    )

    state["llm_output"] = response.choices[0].message.content
    return state

def endnode(state: State):
    print("\n\nEnd Node: Received state:", state)
    return state

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_gemini", chatbot_gemini)
graph_builder.add_node("endnode", endnode)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", evalaute_response)

graph_builder.add_edge("chatbot_gemini", "endnode")
graph_builder.add_edge("endnode", END)


graph = graph_builder.compile()

updated_state = graph.invoke(State({"user_query": "Hey, What is 2 + 2?"}))  
print("\n\nUpdated State after graph invocation:", updated_state)

