# pip install -q langchain-openai langchain-community langchain-core requests duckduckgo-search

from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
import requests
from langchain_community.tools import DuckDuckGoSearchRun

search_tool = DuckDuckGoSearchRun()
results = search_tool.invoke('Top news in Pakistan Today')
print(results)

llm = ChatOpenAI()
llm.invoke('hi') # Testing the llm


# --- Now main code starts ---
# Agent is the main guy which plans everything and Agent Executor just accepts and do whatever Agent ask it to do.

from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub

prompt = hub.pull('hwchase17/react') # Pulls the standard ReAct agent prompt

# Creating ReAct agent manually with the pulled prompt
agent = create_react_agent(
    llm=llm,
    tools=[search_tool],
    prompt=prompt
)
# Wrap it with AgentExecutor
agent_executor = AgentExecutor(
    agent = agent,
    tools = [search_tool],
    verbose=True
)
# Invoke
response = agent_executor.invoke({'input':'3 ways to reach Naran from Lahore'})
print(response)
print(response['output'])
