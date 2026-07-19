# Import necessary libraries from LangChain
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.messages import HumanMessage

# Define a tool to calculate the square of a number
@tool
def square(x: float) -> float:
    """Calculate the square of a number."""
    return x ** 2

# Define a tool to calculate the square root of a number
@tool
def square_root(x: float) -> float:
    """Calculate the square root of a number."""
    return x ** 0.5

# Create an agent that can use the square tool
square_agent = create_agent(
    model='gpt-5-nano',
    tools=[square],
)

# Create an agent that can use the square root tool
sqrt_agent = create_agent(
    model='gpt-5-nano',
    tools=[square_root],
)

# Function to call the square agent
def call_square_agent(x: float) -> float:
    """Call the square agent to calculate the square of a number."""
    response = square_agent.invoke({"message": [HumanMessage(content=f"Calculate the square of {x}")]} )
    return response['messages'][-1].content

# Function to call the square root agent
def call_sqrt_agent(x: float) -> float:
    """Call the square root agent to calculate the square root of a number."""
    response = sqrt_agent.invoke({"message": [HumanMessage(content=f"Calculate the square root of {x}")]} )
    return response['messages'][-1].content

# Example usage of the agents
if __name__ == "__main__":
    number = 16
    print(f"The square of {number} is: {call_square_agent(number)}")
    print(f"The square root of {number} is: {call_sqrt_agent(number)}")