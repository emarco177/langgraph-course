from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool


@tool
def issue_refund(order_id: str, amount: float) -> str:
    """Issue a refund for a customer's order."""
    return f"Refunded ${amount:.2f} for order {order_id}."


agent = create_agent(
    "openai:gpt-6.2-sol",
    tools=[issue_refund],
    system_prompt="You are a support agent. Use issue_refund to refund orders.",
)

print(type(agent))
agent.get_graph().draw_mermaid_png(output_file_path="graph.png")

if __name__ == "__main__":
    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": "Please refund order 1042, it was $30."}
            ]
        }
    )
    print(result["messages"][-1].text)
