from langchain.chat_models import init_chat_model
model = init_chat_model(model='gpt-5-nano')
response = model.invoke('What is the capital of moon?')
print(response.content)
print(response.response_metadata)


# Create Agent
from langchain.agents import create_agent
from langchain.messages import HumanMessage, AIMessage

agent = create_agent(model = model)
response = agent.invoke({
    'messages':[HumanMessage(content='What is the capital of moon?')]
})
print(response)
print(response['messages'][-1].content)
response = agent.invoke(
    {'messages':[HumanMessage(content='What is the capital of moon?'),
                 AIMessage(content='The capital of moon is Luna city.'),
                 HumanMessage(content='Ineresteing, tell me more about luna city')]}
)
print(response)