# Runnables

# Task Specific Runnables
- These are langchain components that have been converted into Runnables so they can be used in pipelines.
- It performs task specific operations like LLM calls, prompting, retrieval etc
- Examples
    1. ChatOpenAI - Runs an LLM Model
    2. PromptTemplate - Formats Prompt Dynamically
    3. Retriever - Retrieves relevant documents

# Runnable Primitives
- Helps connect task specific runnables so we can create complex workflows
- These are fundamental building blocks for structuring execution logic in AI Workflows.
- They help orchestrate execution by defining how different runnables interact(sequentially, in parallel and conditionally etc)
- Examples
    1. RunnableSequence - Runs steps in order ( | operator )
    2. RunnableParallel - Runs multiple steps simultaneously
    3. RunnableMap - Maps the same input across multiple functions
    4. RunnableBranch - Implements conditional logic
    5. RunnableLambda - Wraps custom python function into Runnables
    6. RunnablePassthrough - Just forward input as output(acts as placeholder)

# Runnable Sequence
It is a sequential chain of runnables in LangChain that executes each step one after another, passing the output of one step as the input to the next.
It is useful when you need to compose multiple runnables together in a structured workflow.

# Runnable Parallel
It is a runnable primitive that allows multiple runnables to execute in parallel.
Each runnable receives the same input and processes it independently, producing a dictionary output.

# Runnable Passthrough
It is a special runnable primitive that simply returns the input as output without modifying it.

# Runnable Lambda
It allows you to apply custom python functions within an AI pipeline.
It act as a middleware between different AI componenets, enabling preprocessing, transformation, API calls, filtering and post-processing in LangChain workflows.

# Runnable Branch
It is a control flow component in LangChain that allows you to conditionally route input data to different chains or runnables based on custom logic.
It functions like an if/elif/else block for chains - where define a set of condition functions, each associated with a runnab;e(e.g. LLM call, prompt chain or tool). The first matching condition is executed. If no condition matches, a defaut runnable is used(if provided).

# LangChain Expression Language - LCEL
![alt text](image.png)
Rather than using RunnableSequence normal way, we can use r1, r2, r3 etc to make it simpler, since runnable sequence is the most commonly used runnable.



--- 
Components se baat krne keliye invoke use hota hai or sb mein hota hai