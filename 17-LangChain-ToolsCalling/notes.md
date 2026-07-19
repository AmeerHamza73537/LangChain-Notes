# Tool Binding
Tool binding is the step where you register tools with a Language Model(LLM) so that:
1. The LLM knows what tools are available.
2. It knows what each tool does(via description).
3. It knows what input format to use(via Schema).

CODE = https://colab.research.google.com/drive/1-xMYU9ExZqoySEX-XHAvEaE17PCWvc9H?usp=sharing

# Tool Calling
Tool Calling is the process where the LLM decides, during a conversation or task that it needs to use a specific tool(function) - and generates a structured output with:
1. The name of the tool
2. and the arguments to call it with

The LLM does not actually run the tool - it justs suggest the tool and the input arguments. The actual execution is handled by LangChain or you.


# Tool Execution
Tool Execution is the step where the actual python function is run using the inpt arguments that the LLM suggested during tool calling.
![alt text](image.png)
