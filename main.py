from typing import Literal

from langchain_core.messages import AIMessage
from langgraph.graph import END, START, MessagesState, StateGraph

from chains import first_responder, revisor
from tool_executor import execute_tools

MAX_ITERATIONS = 2


class ReflexionState(MessagesState):
    research_rounds: int


def draft_node(state: ReflexionState):
    """Draft the initial response."""
    response = first_responder.invoke({"messages": state["messages"]})
    return {"messages": [response], "research_rounds": 0}


def revise_node(state: ReflexionState):
    """Revise the answer based on tool results."""
    response = revisor.invoke({"messages": state["messages"]})
    return {"messages": [response], "research_rounds": state["research_rounds"] + 1}


def event_loop(state: ReflexionState) -> Literal["execute_tools", "__end__"]:
    """One batch of tool calls followed by a revision is one research round."""
    last_message = state["messages"][-1]
    if not isinstance(last_message, AIMessage) or not last_message.tool_calls:
        return END
    if state["research_rounds"] >= MAX_ITERATIONS:
        return END
    return "execute_tools"


builder = StateGraph(ReflexionState)
builder.add_node("draft", draft_node)
builder.add_node("execute_tools", execute_tools)
builder.add_node("revise", revise_node)
builder.add_edge(START, "draft")
builder.add_conditional_edges("draft", event_loop, ["execute_tools", END])
builder.add_edge("execute_tools", "revise")
builder.add_conditional_edges("revise", event_loop, ["execute_tools", END])
graph = builder.compile()

if __name__ == "__main__":
    print(graph.get_graph().draw_mermaid())
    res = graph.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Write about AI-Powered SOC / autonomous soc problem domain, list startups that do that and raised capital.",
                }
            ]
        }
    )
    last_message = res["messages"][-1]
    if isinstance(last_message, AIMessage):
        if last_message.tool_calls:
            print(last_message.tool_calls[0]["args"]["answer"])
        else:
            print(last_message.content)
    print(res)
