from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain_openai import OpenAI

# load the document
loader = TextLoader('docs.txt') # Ensure docs.txt exists
documents = loader.load()

# Split the text into smaller Chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = text_splitter.split_documents(documents)

# convert text into embeddings and store in FAISS
vectorstore = FAISS.from_documents(docs, OpenAIEmbeddings())

# Create a retriever (fetches relevant document)
retriever = vectorstore.as_retriever()

# Manually Retrieve Relevant Documents
query = 'What are the key takeways from the document?'
retrieved_docs = retriever.get_relevant_documents(query)

# Combine Retrived Text into a Single Prompt
retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])

# Initialize the LLM
llm = OpenAI(model_name='gpt-3.5-turbo', temperature=0.7)

# Manually Pass Retrieved Text to LLM
prompt = f'Based on the following text, answer the questions: {query} \n\n {retrieved_text}'
answer = llm.predict(prompt)

print('Answer': answer)