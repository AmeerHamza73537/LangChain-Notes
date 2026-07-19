from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage

# chat template
chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history') # added for memory
    ('human', '{query}'),
])
chat_history = []
# load chat history
with open('chat_history.txt') as f:
    chat_history.append(f.readlines())

print(chat_history)

# create prompt
prompt = chat_template.invoke({'chat_history': chat_history, 'query': 'What is the status of my order?'})

print(prompt)