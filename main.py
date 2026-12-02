from dotenv import load_dotenv

load_dotenv()

import sqlite3
import sys

from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command, interrupt


@tool
def issue_refund(order_id: str, amount: float) -> str:
    """Issue a refund for a customer's order."""
    answer = interrupt(f"Approve a ${amount:.2f} refund for order {order_id}? (yes/no)")
    if answer != "yes":
        return "The refund was not approved."
    return f"Refunded ${amount:.2f} for order {order_id}."


checkpointer = SqliteSaver(sqlite3.connect("checkpoints.db", check_same_thread=False))

agent = create_agent(
    "openai:gpt-6.2-sol",
    tools=[issue_refund],
    system_prompt="You are a support agent. Use issue_refund to refund orders.",
    checkpointer=checkpointer,
)

print(type(agent))
agent.get_graph().draw_mermaid_png(output_file_path="graph.png")

config = {"configurable": {"thread_id": "order-1042"}}

if __name__ == "__main__":
    if len(sys.argv) == 1:
        result = agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": "Please refund order 1042, it was $30."}
                ]
            },
            config,
        )
        print(result["__interrupt__"][0].value)
    else:
        result = agent.invoke(Command(resume=sys.argv[1]), config)
        print(result["messages"][-1].text)
