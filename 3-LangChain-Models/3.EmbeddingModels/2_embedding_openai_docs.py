from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model = "text-embedding-3-large", dimensions=32)

documents = [
    "Some random notes about Islamabad, the capital of Pakistan.",
    "Some other random notes about Karachi, the largest city of Pakistan.",
]

result = embedding.embed_documents(documents)
print(str(result))