# Contents of `multi_agent.py`

# filepath: langchain-learning-notes/code/module-02/multi_agent.py

# Creating Sub Agents
from langchain.tools import tool
from langchain.agents import create_agent

@tool
def square_root(x: float) -> float:
    """Calculate the square root of the number."""
    return x ** 0.5

@tool
def square(x: float) -> float:
    """Calculate the square of a number."""
    return x ** 2

# Create agents
subagent_1 = create_agent(
    model='gpt-5-nano',
    tools=[square_root],
)
subagent_2 = create_agent(
    model='gpt-5-nano',
    tools=[square],
)

# Calling Sub Agents
from langchain.messages import HumanMessage

@tool 
def call_subagent1(x: float) -> float:
    """Call subagent 1 in order to calculate the square root of a number."""
    response = subagent_1.invoke({"message": [HumanMessage(content=f"Calculate the square root of {x}")]} )
    return response['messages'][-1].content

def call_subagent2(x: float) -> float:
    """Call subagent 2 in order to calculate the square of a number."""
    response = subagent_2.invoke({"message": [HumanMessage(content=f"Calculate the square of {x}")]} )
    return response['messages'][-1].content

# Creating the main Agent
main_agent = create_agent(
    model='gpt-5-nano',
    tools=[call_subagent1, call_subagent2],
    system_prompt='You are a helpful assistant which can call agents to calculate the square root and square of a number.'
)

# Example usage
question = 'What is the square root of 456?'
response = main_agent.invoke({"messages": [HumanMessage(content=question)]})
print(response)