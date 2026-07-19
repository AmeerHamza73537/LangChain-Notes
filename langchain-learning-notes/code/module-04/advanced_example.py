# Import necessary modules from LangChain
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.messages import HumanMessage

# Define a tool to calculate the square root of a number
@tool
def square_root(x: float) -> float:
    """Calculate the square root of the number."""
    return x ** 0.5

# Define a tool to calculate the square of a number
@tool
def square(x: float) -> float:
    """Calculate the square of a number."""
    return x ** 2

# Create sub-agents for specific tasks
subagent_1 = create_agent(
    model='gpt-5-nano',
    tools=[square_root],
)

subagent_2 = create_agent(
    model='gpt-5-nano',
    tools=[square],
)

# Function to call subagent 1 for square root calculation
@tool 
def call_subagent1(x: float) -> float:
    """Call subagent 1 to calculate the square root of a number."""
    response = subagent_1.invoke({"message": [HumanMessage(content=f"Calculate the square root of {x}")]} )
    return response['messages'][-1].content

# Function to call subagent 2 for square calculation
def call_subagent2(x: float) -> float:
    """Call subagent 2 to calculate the square of a number."""
    response = subagent_2.invoke({"message": [HumanMessage(content=f"Calculate the square of {x}")]} )
    return response['messages'][-1].content

# Create the main agent that utilizes the sub-agents
main_agent = create_agent(
    model='gpt-5-nano',
    tools=[call_subagent1, call_subagent2],
    system_prompt='You are a helpful assistant that can call agents to calculate the square root and square of a number.'
)

# Example usage of the main agent
question = 'What is the square root of 456?'
response = main_agent.invoke({"messages": [HumanMessage(content=question)]})
print(response)