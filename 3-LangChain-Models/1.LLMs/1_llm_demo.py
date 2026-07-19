from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()   # Load environment variables from .env file

llm = OpenAI(model='gpt-3.5-turbo-instruct') # Initialize the OpenAI LLM with the specified model
result = llm.invoke("What is the capital of Pakistan.") # Invoke the LLM with a prompt to generate a short poem about the ocean
print(result)

# OLD CODE - DON'T USE IT

