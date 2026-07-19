from langchain.tools import tool
from typing import Dict, Any
from tavily import TavilyClient
from langchain.messages import HumanMessage, AIMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

tavily_client = TavilyClient()

@tool
def web_search(query:str) ->Dict[str, Any]:
    '''Search the web for information'''
    return tavily_client.search(query)

system_prompt= """
    You are a personal chef. The user will give you a list of ingredients they have left overin their house. Using the web search tool, search the web for recipes that can be made with the ingredients they have. Return recipe suggestions and eventually the recipe instruction to the user if requested.
"""

agent = create_agent(
    model='',
    tools=[web_search],
    system_prompt=system_prompt,
    checkpointer=InMemorySaver()
)

config = {"configurable":{"thread_1":"1"}}
response = agent.invoke(
    {"messages":[HumanMessage(content="I have some leftover chicken and rice. What can I make?")]},
    config
)
print(response['message'][-1].content)

