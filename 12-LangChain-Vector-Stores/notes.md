# Vector Stores
A vector store is a system designed to store and retrieve data represented as numerical vectors.

# Key Features
1. Storage - Ensures that vectors and their associated metadata are retained, whether in-memory for quick lookups ot on-disk for durability and large-scale use.
2. Similarity Search - Helps retrieve the vectors most similar to a query vector.
3. Indexing - Provide a data structure or method that enables fast similarity searches on high dimensional vectors(e.g. approximate nearest neighbour lookup).
4. CRUD Operations - Manage the lifecycle of data - adding new vectors, reading them, updating existing entries, removing outdated vectors.

# Use Cases
1. Semantic Search
2. RAG
3. Recommendor System
4. Image/Multimedia Search

Embeddin vectors can't be stored in normal relational databases like mysql or oracle etc

# Vector Store vs Vector Databases
- Vector Store:
1. Typically refers to a lightweight library or service that focuses on storing vectors(embeddings) and performing similarity serach.
2. May not include many traditional database features like transactions, rich query languages or role based acces control.
3. Ideal for prototyping, smaller-scale applications.
4. Examples: FAISS(where you store vector and can query them by similarity, but you handle persistence and scalling separately).

- Vector Database:
1. A full fledged database system designed to store and query vectors.
2. Offers additional "databases-like" features:
    - Distributed architecture for horizontal scalling.
    - Durability and Persistence(replication, backup/restore).
    - Metadata handling(schemas, filters).
    - Potential for ACID or near-ACID guarantees.
    - Authentication/Authorization and more advanced security 
3. Geared for production environment with significant scalling, large dataset.
4. Examples: Milvus, Qdrant, Weaviate


"In short, If there is a system that lets you store and retrieve data from it then it is Vector Store and if it allows more things like Distribution system and backup system and ACID Transactions and Concurrency Control(multiple users can communicate with database together) etc then it is a vectore database. Thus A vector database is a vector store with extra database fetures like clustering, scaling, security, metadata filtering and durability etc."

# Vector Stores in LangChain
1. Supported Stores: It integrates with multiple vector stores giving you flexibility in scale, feature, and deployment. 
2. Common Interface: A uniform Vector store API lets you swap out one backend for another with minimal code changes.
3. Metadata Handling: Most vector stores in LangChain allows you to attach metadata to each document, enabling filter based retrieval.
![Vector Store in LangChain](image.png)

# Chroma Vector Store
Chroma is a lightweight, open source vector database that is especially friendly for local development and small to medium scale production needs.

![Libraries to be installed](image-1.png)

Code Link = https://colab.research.google.com/drive/1VwOywJ9LPSIpKWKj9vueVoexSCzGHXNC?usp=sharing
