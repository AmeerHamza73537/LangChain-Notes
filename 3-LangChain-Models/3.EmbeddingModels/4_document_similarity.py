from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = OpenAIEmbeddings(model = "text-embedding-3-large", dimensions=300)

documents = [
    "Islamabad is the capital of Pakistan.",
    "Karachi is the largest city of Pakistan.",
    "Lahore is the second largest city of Pakistan.",
]

query = "What is the capital of Pakistan?"

doc_embeddings = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

scores = cosine_similarity([query_embedding], doc_embeddings)[0]
index, score = sorted(list(enumerate(scores)), key=lambda x:x[1])[-1]

print(query)
print(documents[index])
print("Similarity Score is: ", score)