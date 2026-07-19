# rag_example.py

from langchain.chains import RetrievalQA
from langchain.llms import OpenAI
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Load documents
def load_documents(file_path):
    loader = TextLoader(file_path)
    documents = loader.load()
    return documents

# Split documents into manageable chunks
def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    split_docs = text_splitter.split_documents(documents)
    return split_docs

# Create a vector store from the documents
def create_vector_store(split_docs):
    embeddings = OpenAIEmbeddings()
    vector_store = FAISS.from_documents(split_docs, embeddings)
    return vector_store

# Create a RetrievalQA chain
def create_retrieval_qa(vector_store):
    llm = OpenAI(model_name="gpt-3.5-turbo")
    retrieval_qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_store.as_retriever()
    )
    return retrieval_qa

# Main function to execute the RAG example
def main():
    file_path = "path/to/your/documents.txt"  # Update with your document path
    documents = load_documents(file_path)
    split_docs = split_documents(documents)
    vector_store = create_vector_store(split_docs)
    retrieval_qa = create_retrieval_qa(vector_store)

    # Example query
    query = "What is the significance of Retrieval-Augmented Generation?"
    response = retrieval_qa.run(query)
    print("Response:", response)

if __name__ == "__main__":
    main()