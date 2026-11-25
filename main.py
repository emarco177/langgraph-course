import sqlite3
from typing import Literal, TypedDict

from dotenv import load_dotenv
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

load_dotenv()


class State(TypedDict):
    input: str
    user_feedback: str


def step_1(state: State) -> None:
    print("---Step 1---")


def human_feedback(state: State) -> Command[Literal["step_3", "__end__"]]:
    print("---human_feedback---")
    feedback = interrupt("Please provide feedback:")
    if feedback == "approve":
        return Command(update={"user_feedback": feedback}, goto="step_3")
    return Command(update={"user_feedback": feedback}, goto=END)


def step_3(state: State) -> None:
    print("---Step 3---")


builder = StateGraph(State)
builder.add_node("step_1", step_1)
builder.add_node("human_feedback", human_feedback)
builder.add_node("step_3", step_3)

builder.add_edge(START, "step_1")
builder.add_edge("step_1", "human_feedback")
builder.add_edge("step_3", END)

conn = sqlite3.connect(database="checkpoints.sqlite", check_same_thread=False)
memory = SqliteSaver(conn=conn)
graph = builder.compile(checkpointer=memory)

graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

if __name__ == "__main__":
    thread = {"configurable": {"thread_id": "777"}}

    initial_input = {"input": "hello world"}

    for event in graph.stream(initial_input, thread, stream_mode="values"):
        print(event)

    state = graph.get_state(thread)
    print(state.next)
    print(state.values)

    user_input = input(state.interrupts[0].value)

    for event in graph.stream(Command(resume=user_input), thread, stream_mode="values"):
        print(event)

    print("--State history--")
    for snapshot in graph.get_state_history(thread):
        print(snapshot.next, snapshot.values)
