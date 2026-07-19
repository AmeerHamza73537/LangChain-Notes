from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda

load_dotenv()

class Feedback(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(description='Give the sentimnet of the feedback')

model = ChatOpenAI()
parser = StrOutputParser()
parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template='Classify the sentiment of the following feedback text into postiive or negative \n {feeback} \n {format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction': parser2.get_format_instructions()}
)
prompt2 = PromptTemplate(
    template='Write an appropiate response to this postive feedback {feedback}',
    input_variables=['feedback']
)
prompt3 = PromptTemplate(
    template='Write an appropiate response to this negative feedback {feedback}',
    input_variables=['feedback']
)

classifier_chainiv = prompt1 | model | parser

branch_chain = RunnableBranch(
    (lambda x:x['sentiment'] == 'postive', prompt2 | model | parser),
    (lambda x:x['sentiment'] == 'negative', prompt3 | model | parser),
    RunnableLambda(lambda x: 'Could not Find Sentiment')    
)

chain = classifier_chainiv | branch_chain
chain.invoke({'feedback':'This is a terrible phone'})
chain.get_graph().print_ascii()