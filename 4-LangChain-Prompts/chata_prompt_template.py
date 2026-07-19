from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert'), # replacement of system message
    ('human', 'Explain in simple terms, what is {topic}') # # replacement of human message
])
# If we use system and huamn message here, it will show domain and topic keyword rather than what the input is. So we will use the invoke method to replace the keywords with the input values.
prompt = chat_template.invoke({'domain': 'cricket', 'topic': 'Duckworth-Lewis method'})

print(prompt)