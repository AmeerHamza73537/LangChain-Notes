Components in LangChain:
1-Models
2-Prompts
3-Chains
4-Memory
5-Indexes
6-Agents

# 1-Models
Models are the core interfaces through which you interact with AI models.
Model is used to communicate with different AI models with minimum chnge in Code
The biggest problems that models solve is that we don't need to write entirely separate code for differnet AI LLM's to interact with

2 types of Models:
1- Language Models --> You give text as input and get text as output. These are LLM's.
2- Embedding Models --> You give text as input and get vector as output and their main use case is Semantic Search(In semantic search, search is being done on the basis of similarity).

# 2-Prompts
Prompts are very very important in the world of LLM's
Since LLM'S depends a lot on Prompts so LangChain thought that they should have a component for handling prompts.
![alt text](prompt2.png)
![alt text](image.png)
![alt text](image-1.png)

# 3-Chains
We can build pipelines in LangChains.
Chains help you by taking the output of one stage and using it as an input for the other stage and you don't have to manually write code fot it
![alt text](image-2.png)
Pichle stage ka output agli stage ka input bn jata
With the help of chains, we can create complex pipelines.

2 types of Chains:
1- Parallel Chains --> Where process running in parallel and together. ![alt text](image-3.png)
2- Conditional Chains --> Where process are done on conditions and can run different process based on conditions. ![alt text](image-4.png)

# 4-Indexes
Indexes connect your application to external knowledge such as PDFs, websites or applications.
It includes:
-- Document Loader
-- Text Splitter
-- Vector Storage
-- Retrievers


Lets say if I work on an XYZ company and I goes to Chatgpt and ask, what is the leave policy or notice policy in my XYZ company? Do you think the chatgpt would be able to aanswer? No because these questions were asked on the basis of proviate company data and chatgpt didn't see that data. So, is there any solution to it? Yes, by connecting chatgpt to an external knowledge source of my company such as rule book and then chatgpt would be able to answer.![alt text](image-5.png)

First, we will upload the rule book on the cloud and then the DOCUMENT LOADER will load that pdf and then it will split the text using TEXT SPLITTER separating the pages and embedding them in vectors, then those vectors will store in DATABASE and whenever a user ran a query than the vectors of the rule book will be RETRIEVED, SEMANTIC SERCH will be done on the rule book database and the relevant answer will be given to the user.

# 5-Memory
"LLM API's calls are stateless"
![alt text](image-6.png)
Basically there is no link or connection between the first and second prompt or user request. So, we use memory model for it.

types of Memory:
Conversation Buffer Memory --> Stores a transcript of recent messages. Great for short chats but can grow large quickly.
Conversation Buffer Window MEMORY --> Only keeps the last N interactions to avoid exccessive token usage.
Summarizer Based Memory --> Periodically summarizes older chat segments to keep a condensed memory footprint.
Custom Memory --> For advanced use cases, you can store specialized state(e.g. the users prefernces or key facts about them) in a custom memory class.

# 6-Agents
AI Agent is a chatbot with super powers, it can communicate with chatbot and it can perform tasks.
AI Agents have Reasoning Capabilities and access to Tools.