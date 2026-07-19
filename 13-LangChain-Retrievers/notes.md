# Retrievers
A Retriever is a component in langchain that fetches relevant documents from a data source in response to user's query.
There are multiple types of retrievers. All retrievers are runnables.

# Types of Retrievers
![Types](image.png)
 ---- Data Source
# Wikipedia Retriever
It is a retiever that queries the wikipedia api to fetch relevant content for a given query.
How it Works:
- You give it a query.
- It sends the query to Wikipedia's Api
- It retieves the most relevant articles.
- It returns them as LangChain document objects.

CODE = https://colab.research.google.com/drive/1vuuIYmJeiRgFHsH-ibH_NUFjtdc5D9P6?usp=sharing

# Vector Store Retriever
It is the most common type of retriever that lets you search and fetch documents from a vector store based on semantic similarity using vector embeddings.
How it works:
- You store your documents in a vector store(like FAISS).
- Each document is converted into a dense vector using an embedding model.
- When the user enters a query:
    Its also turned into a vector.
    The retriever compares the query vector with the stored vector.
    It retrieves the top k-most similar ones.

 ---- Retrieval Mehanism
# Maximal Marginal Relevance
MMR makes sure that the data he is retrieving, not only relevant but also very different from each other. mtlab relevant ho data lekin ek dosrey se bht different ho
![alt text](image-1.png)

# Multi Query Retriever
![alt text](image-2.png)
tries removing ambiguity of user query
