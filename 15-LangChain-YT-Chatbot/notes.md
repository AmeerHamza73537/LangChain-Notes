# Youtube Chatbot using LangChain


pip install youtube-transcript-api langchain-community langchain-groq faiss-cpu sentence-transformers tiktoken


![alt text](image.png)

![Chains](image-2.png)

question -> _______________________________________                     
                                                   |-> prompt -> llm -> parser
question -> retriever -> relevant context__________|