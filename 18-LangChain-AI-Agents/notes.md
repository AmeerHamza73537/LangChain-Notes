# AI Agent
- An AI Agent is an intelligent system that receives a high-level goal from a user and autonomously plans, decides and executes a sequence of actions by using external tools, APIs, or knowing sources - all while maintaining context, reasoning over multiple steps, adapting to new information, and optimizing for the intended outcome.
- AI Agent uses LLM for reasoning purposes and tools for performing actions.
- AI Agent = LLM + Tools

# Characteristics
1. Goal Driven - You tell the agent what you want, not how to do it.
2. Autonomous Planning - Agent breaks down the problem and sequence tasks on its own.
3. Tool-Using - Agent calls APIs, calculators, search tools etc.
4. Context-Aware - Maintains memory across steps to inform future actions.
5. Adaptive - Rethinks plan when things change(e.g. API fails, no data).

# ReAct
ReAct is a design pattern used in AI Agents that stands for REasoning + ACTing. It allows a Large Language Model(LLM) to interleave internal reasoning(Thought) with external actions(like tool use) in a structured, multi-step process.
Instead of generating an answer in one go, the model thinks step by step, deciding what it needs to do next and optionally calling tools(APIs, calculators, web searches etc) to help it.

ReAct is useful for:
- Multi step problems
- Tool Augumented taks(web-search, database lookups etc)

In ReAct, you do mainly three things which are Thought, Action and Observation until unless the final answer is obtained.

- ReAct First's Published Paper Title = React: synergizing reasoning and action in language models

# Agent & Agent Executor
Agent is the main guy that plans and decides everything that how the task will be executed, what tools will be used and Agent Executor is the guy that performs all the tasks, call all the tools that Agent told it to do so that the tasks can be performed.

Agent Execurot orchesterates the entire loop:
1. Send inputs and previous messages to the agent.
2. Gets the next action from the agent.
3. Executes that tool with provided input.
4. Adds the tools's observations back into the history.
5. Loops again with updated history until the agent says the Final Answer.
![alt text](image.png)

# Creating an Agent
agent = create_react_agent(
    llm = llm,
    tools=[searc_tool],
    prompt = prompt
)
![prompt](image-1.png)
![flow](image-2.png)
So, basically for creating an agent, we need an llm, some tools that the agent will use to peform actions and a prompt which can be imported.
Then the user query and thought trace (which is the whole previous chat) is given to the Agent and which if provides another action then the tool is called and again the whole loop of user query adn thought trace starts again and if the agent provides final output then it will end the loop.

# Creating Agent Executor
agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool],
    verbose=True
)
It has two main tasks, run the loop and execute the tool.

# Flow Chart
![1](image-3.png)
![2](image-5.png)
![3](image-6.png)
Updated ScratchPad se phr seedha 3rd step of flow chart per jata hai process

