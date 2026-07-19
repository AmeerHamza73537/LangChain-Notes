# Module 02: Agents in LangChain

## Overview
In LangChain, agents are components that can perform specific tasks by leveraging various tools and models. This module covers the creation, management, and invocation of agents, providing practical examples to illustrate their functionality.

## Key Concepts

### What are Agents?
Agents in LangChain are designed to handle specific tasks by utilizing tools and models. They can be thought of as specialized assistants that can perform computations, retrieve information, or interact with users.

### Types of Agents
1. **Single Agent**: An agent that performs a single task using one tool.
2. **Multi-Agent**: An agent that can invoke multiple sub-agents to perform different tasks.

## Creating Agents

### Step 1: Import Necessary Libraries
To create agents, you need to import the required classes and functions from LangChain.

```python
from langchain.tools import tool
from langchain.agents import create_agent
```

### Step 2: Define Tools
Tools are functions that agents can use to perform specific tasks. Below are examples of two tools: one for calculating the square root and another for calculating the square of a number.

```python
@tool
def square_root(x: float) -> float:
    """Calculate the square root of the number."""
    return x ** 0.5

@tool
def square(x: float) -> float:
    """Calculate the square of a number."""
    return x ** 2
```

### Step 3: Create Sub-Agents
Sub-agents can be created using the `create_agent` function, specifying the model and the tools they will use.

```python
subagent_1 = create_agent(
    model='gpt-5-nano',
    tools=[square_root],
)

subagent_2 = create_agent(
    model='gpt-5-nano',
    tools=[square],
)
```

### Step 4: Invoke Sub-Agents
To call the sub-agents, you can define functions that send messages to them and retrieve their responses.

```python
from langchain.messages import HumanMessage

@tool 
def call_subagent1(x: float) -> float:
    """Call subagent 1 to calculate the square root of a number."""
    response = subagent_1.invoke({"message": [HumanMessage(content=f"Calculate the square root of {x}")]} )
    return response['messages'][-1].content

def call_subagent2(x: float) -> float:
    """Call subagent 2 to calculate the square of a number."""
    response = subagent_2.invoke({"message": [HumanMessage(content=f"Calculate the square of {x}")]} )
    return response['messages'][-1].content
```

### Step 5: Create the Main Agent
The main agent can invoke the sub-agents to perform tasks based on user input.

```python
main_agent = create_agent(
    model='gpt-5-nano',
    tools=[call_subagent1, call_subagent2],
    system_prompt='You are a helpful assistant which can call agents to calculate the square root and square of a number.'
)
```

### Step 6: Example Usage
You can now use the main agent to answer questions related to square roots and squares.

```python
question = 'What is the square root of 456?'
response = main_agent.invoke({"messages": [HumanMessage(content=question)]})
print(response)
```

## Summary
This module provided an overview of agents in LangChain, including how to create and manage them. By leveraging tools and sub-agents, you can build complex systems capable of performing a variety of tasks. The provided code examples serve as a foundation for further exploration and experimentation with agents in LangChain.

## Additional Resources
- [LangChain Documentation](https://langchain.readthedocs.io/)
- [LangChain GitHub Repository](https://github.com/langchain/langchain)

## Diagrams
Refer to the `images/diagrams.md` file for visual representations of agents and their interactions within LangChain.