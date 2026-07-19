from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langchain_core.messages import HumanMessage
import requests


@tool
def multiply(a: int, b:int) -> int:
    """Multiplies two numbers."""
    return a * b

print(multiply(3, 4))  # Output: 12
print(multiply.__name__)
# print(multiply.description)
print(multiply.__doc__)
print(multiply.__annotations__)