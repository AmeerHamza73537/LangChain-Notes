from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4', temperature=0.7, max_completion_tokens=10)
result = model.invoke('What is the capital of Pakistan?')
print(result)

print(result.content) # Print the content of the response

# Temperature controls the randomness of the output. A higher temperature (0.7 - 1.5) will result in more random, creative and diverse responses, while a lower temperature (0.0 - 0.3) will make the output more focused and deterministic and predictable.

