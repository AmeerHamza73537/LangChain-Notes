# Tools
A tool is just a Python function that is packaged in a way the LLM can understand and call when needed.

- LLMs(like ChatGPT) are great at:
1. Reasoning
2. Language Generation

- But they can't do things like:
1. Access live data(weather, news)
2. Do reliable math
3. Call APIs
4. Run Code
5. Interact with a database

How tools fits into the Agent ecosystem?
An AI agent is an LLM powered system that can automously think, decide and take actions using external tools or APIs to achieve a goal.

AGENT = LLM(Reasoning & Decision Making) + Tools(Action)

# Built in Tools
A builtin tool is a tool that LangChain already provides for you - its a pre built, production ready and requires minimal or no setup.
You don't have to write the function logic itself, you just import and use it.


-    Built-in Tool                                         Uses
1. DuckDuckGoSearchRun                             Web Search via DuckDuckGo
2. WikipediaQueryRun                               Wikipedia Summary
3. PythonREPLTool                                  Run raw Python Code
4. Shell Tool                                      Run Shell Commands
5. RequestsGetTool                                 Make HTTP Get Request
6. GmailSendMessageTool                            Sends email via gmail
7. SlackSendMessageTool                            Post message to Slack
8. SQLDatabaseQueryTool                            Run SQL Queries

# Custom Tools
A custom tool is a tool that you define yourself
- Use them when:
1. You want to call your own APIs
2. You want to encapsulate business logic.
3. You want the LLM to interact with your database, product, or app.

How to create a custom tool
1. Write function logic
2. Define datatypes
3. Add @tool 


![ways to create tools](image.png)

A Structured Tool in LangChain is a special type of tool where the input to the tool follows a structured schema, typically defined using a Pydantic model.


Base Tool is the abstract class for all the tools in LangChain. It defines the core structure and interface that any tool must follow, whether its a simple one-liner or a fully customized function.
All other tool types like @tool, StructuredTool are build on top of BaseTool.
![Custom Function Using Base Tool](image-2.png)

# Toolkits
A toolkits is just a collection =(bundle) of related tools that serve a common purpose - packed together for convenience and reusability.
In LangChain:
- A toolkit might be: GoogleDriveToolkit
- and it can contain the following tools:
    1. GoogleDriveCreateFileTool: Upload a file
    2. GoogleDriveSearchTool: Search for a file by name/content
    3. GoogleDriveReadFileTool: Read contents of a file

![alt text](image-3.png)
![alt text](image-4.png)