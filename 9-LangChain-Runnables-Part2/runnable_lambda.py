from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda

load_dotenv()

def word_count(text):
    return len(text.split())
# runnable_word_counter = RunnableLambda(word_Counter)
# print(runnable_word_counter.invoke("This is a test sentence."))  # Output: 6

prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)
model = ChatOpenAI()
parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt1, model, parser)
parallel_chain = RunnableParallel({
    'joke':RunnableSequence(prompt1, model, parser), 
    'word_count': RunnableLambda(word_count)
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)
result = final_chain.invoke({'topic': 'chickens'})  # Output: {'joke': 'Why did the chicken cross the road? To get to the other side!', 'word_count': 10}

final_result = """{} \n word count - {}""".format(result['joke'], result['word_count'])
print(final_result)