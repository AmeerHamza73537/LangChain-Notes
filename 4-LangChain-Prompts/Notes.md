# Prompts
Prompts are the input instructions or queries given to a model to guide its output.

2 Types of Prompts:
1. Text based Prompts --> It means thaht you are sending prompts in text based.
2. Multimodal Prompts --> Send an Image/Video/Audio etc and can ask questions on it.


# Static and Dynamic Prompts


This one below is a dynamic prompt cuz here the user will add values.
Please summarize the research paper titled "{paper_inpuit}" wit the following specifications:
Explaiantion Style: {style_input} --? Style can be heavy, simple, mathematical
Explanation Length: {length_input} --> Short, Long
1. Mathematical Details:
- Include relevant mathematical equations if present in the paper.
- Explain the mathematical concepts using simple, intuiotive code snippets where applicable.
2. Analogies:
- Use relatable analogies to simplify complex ideas.
If certain information is not available in the paper, respond with "Insufficient Information Avaialable" isntead of guessing.
Ensure the summary is clear, accurate and aligned with the provided style and length.

# Prompt Template
A Prompt Template in LangChain is a structured way to create prompts dynamically by inserting variables into a predefined template. Instead of hardcoding prompts, PromptTemplate allows you to define placeholders that can be filled at runtime with different inputs.
This makes it reusable, flexible, and easy to manage, especially when working with dynamic user inputs or automated workflows.

Why use PromptTemplate over f string?
1. Default Validation(validate_template=True)
2. Reusability
3. LangChain Ecosystem(prompt generator is tightly coupled with langchain ecosystem)

# Message
3 types of messages in LangChain
1. System Message(Message which is normally sent in the start of the conversation)
2. Human Message
3. AI Message

![alt text](image.png)


# Message Placeholder
A MessagePlaceholder in LangChain is a special placeholder used inside a ChatPromptTemplate to dynamically insert chat history or a list of messges at runtime.