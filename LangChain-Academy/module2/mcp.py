from mcp.server.fastmcp import FastMCP
from tavily import TavilyClient
from typing import Dict, Any
from requests import get

mcp = FastMCP[Any]("mcp_server")
taily_client = TavilyClient()

# Tools for seraching the web
@mcp.tool()
def search_web(query:str)->Dict[str, Any]:
    """Search the web for information"""
    results = taily_client.search(query)
    return results

# Resources - provide access to langchain-ai repo files
@mcp.resource("github://langchain-ai/langchain-mcp-adaptors/blob/main/Readme.md")
def github_file():
    """Resources for accessing langchain-ai/langchain-mcp-adaptors/Readme.md file"""
    url=f"https://raw.githubusercontent.com/langchain-ai/langchain-mcp-adaptors/blob/main/Readme.md"
    try:
        resp = get(url)
        return resp.text
    except Exception as e:
        return f"Error: {str(e)}"
    
# Prompt Template
@mcp.prompt()
def prompt():
    """Analyze data from a langchain-ai repo file with comprehensive insights"""
    return """
        You are a helpful assistant that answers user questions about LangChain, LangGraph and LangSmith.

You can use the following tools/resources to answer user questions:
- search_web: Search the web for information
- github_file: Access the langchain-ai repo files

If the user asks a question that is not related to LangChain, LangGraph or LangSmith, you should say "I'm sorry, I can only answer questions related to LangChain, LangGraph and LangSmith."

You may try multiple tool and resource calls to answer the user's question.

You may also ask clarifying questions to the user to better understand their question. 
"""

if __name__ == "__main__":
    mcp.run(transport="stdio")



#  ---- Local MCP Server ----
from langchain_mcp_adapters.client import MultiServerMCPClient
client = MultiServerMCPClient(
    {
        "local_server":{
            "transport":"stdio",
            "command":"python",
            "args":["../module2/mcp.py"]
        }
    }
)

# ---- Online MCP Server ----
client = MultiServerMCPClient(
    {
        "time":{
            "transport":"stdio",
            "command":"uvx",
            "args":[
                "mcp-server-time",
                "--local-timezone=America/New_York"
            ]
        }
    }
)
tools = client.get_tools()
