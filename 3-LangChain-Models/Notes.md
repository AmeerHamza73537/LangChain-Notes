Model component in langchain is a crucial part of the framework designed to facilitte the interactions with various Language and Embedded models.
It abstracts the complexity of directly working with different LLMs, chat models and different embedded models, providing a uniform interface to communicate with them. This makes it easier to build applications that rely on AI generated texts, text embedding for similarity search and RAG.

Large Languge Models --> Chatbots
Embedded Models--> RAG based applications

![alt text](image.png)
![alt text](image-1.png)

# 1-Large Languge Models
Language models are AI systems designed to process, generate and understand natural language text.

Types of Language Models:
LLMs --> General Purpose models that is used for raw text generation. They take a string as input and returns a string as output. These are traditionally older models and are not much used now.
Chatbots --> Language models that are specialized for conversational tasks. They take a sequence of messages as input and return cht message as output(as opposed to using plain text). These are traditionally newer models and used more in comparison to the LLM's.

![Comparison Table of LLM's and Chatbots](image-2.png)


# Open Source Models
Open Source Language Models are freely available AI models that can be downloaded, modified, fine-tuned and deployed without restrictions from a central provider. Unlike closed source models like Open AI etc open source models allow full control and customizations.
![Comparison of Open Source and Closed Source Models](image-3.png)

In Open source Models, we can either use them by utilizing Hugging Face API's or by running them locally.
Disadvantages of Open Source Models:
- High Hardware Requirements
- Setup Complexity
- Lack of RLHF - less fine tunning
- Limited Multimodal Abilities