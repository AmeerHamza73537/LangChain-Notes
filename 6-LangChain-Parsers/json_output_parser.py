from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

llm = HuggingFaceEndpoint(
    repo_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task='text-generation'
)
model = ChatHuggingFace(llm=llm)
parser = JsonOutputParser()
template = PromptTemplate(
    template='Give me five facts about {topic} {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)
# when we use json output parser, so on forming prompt, we sent additional information that what kind of output you want? or yeh instruction apko apka get format wala functiona btaa hai or yeh run time se pehle he fill hojata hai isliye isko hum partial kehte hain

# prompt = template.format()
# result = model.invoke(prompt)
# final_result = parser.parse(result.content)
# print(final_result)
# print(type(final_result))

chain = template | model | parser
result = chain.invoke({'topic': 'black hole'}) # In this way, we need to send a dictionary here for chain cases
print(result)

# Python treats json objects as dictionary