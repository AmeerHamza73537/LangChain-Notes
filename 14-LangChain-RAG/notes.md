# RAG
RAG has 4 main components: 
    Document Loader
    Text Splitter
    Vector Store
    Retrievers

# Why RAG was neeeded?
LLM's are giant transformer-based neural network architecture. We pretrained LLM's on huge amount of data. LLM's store all this data in the form of parameter's(numbers) which is why it is called Parametric Knwoledge and that's why it is said that more paramters, better model.


| Query | -----> | LLM | -----> | Response |

- Where LLM's fail?
1. Private data can't be accessed by LLM because it has never reached or accessed that data.
2. Every LLM has a knowledge cut of date.
3. Hallucination

These problems can be solved by Fine Tunning. Fine Tunning is basically you train a pre-trained model on a specific domain base data. ![alt text](image.png) ![alt text](image-1.png)

Issues with Fine Tunning:
LLM -> Train
Technical Expertise
Cost

- To solve it, there comes In Context Learning. In-Context Learning is a core capability of Large Language Models like GPT-3/4 where the models learn how to solve a task purely by seeing the examples in the prompt, without updating the weight. It is an "Emergent Property" of LLM's.![Language Models are FEW-Short Learners](image-2.png)

- Emergent Property is a behaviour or ability that suddently appears in a system when it reaches a certain scale or complexity - even though it was not explicitly programmed or expected from the individual components.

# What is RAG?
- RAG is a way to make a language model smarter by giving it extra information at the time you ask your question.![alt text](image-3.png)

# How RAG?
RAG is based on the merging of Information Retrieval and Text Generation. RAG uses these 4 steps to peform its functions:

1. Indexing - It is the creation of external knowledge base which is then used to create context to solve any query.![1](image-4.png) ![2](image-5.png) ![3](image-6.png) ![4](image-7.png)
2. Retrieval - Finding Relevant Data ![1](image-8.png) ![2](image-9.png) 
3. Augumentation - Indexing + Retrieval, its basically prompt creation ![Step 4 is fetching](image-10.png) ![image](image-11.png) 
4. Generation - LLM use in-context learning, text generation capability, its own data to answer query. ![1](image-13.png) ![2](image-12.png)
