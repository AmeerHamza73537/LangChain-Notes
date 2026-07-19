from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import ShellTool

# Duck Duck Go Search
search_tool = DuckDuckGoSearchRun()
result = search_tool.invoke('What is the capital of France?')
print(result)

# Shell Tool
shell_tool = ShellTool()
results = shell_tool.invoke('echo Who am I?')
print(results)

# Custom Tools
from langchain_core.tools import tool
# Step 1 - Create a Function
def multiply(a,b):
    """Multiply 2 numbers"""
    return a*b

# Step 2 - Add type hints
def multiply(a:int, b:int) -> int:
    """Multiply 2 numbers"""
    return a*b
# Step 3 - add tool decorator
@tool
def mulitply(a:int, b:int) -> int:
    """Multiply 2 numbers"""
    return a*b

result = multiply.invoke({'a':3, 'b':4})
print(result)



# Method 2 - Custom Tools using Structured Tool
from langchain.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(required=True, description='The first number to add')
    b: int = Field(required=True, description='The second number to add')

def multiply_func(a:int, b:int) -> int:
    return a*b

multiply_tool = StructuredTool.from_function(
    func=multiply_func,
    name='multiply',
    description='Multiply 2 numbers',
    args_Schema=MultiplyInput,
)
result = multiply_tool.invoke({'a':3, 'b':4})
