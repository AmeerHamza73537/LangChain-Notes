# Output Parsers
Output Parsers in LangChain help convert raw LLM responses into structured formats like JSON, CSV, Pydantic models and more. They ensure consistency, validation and ease of use in applications.

Types of Parsers mostly used
1. String Output Parser
2. Json Output Parser
3. Structured Output Parser
4. Pydantic Output Parser
# String Output Parser
It is the simplest output parser in LangChain. It is used to parse the output of an LLM and return it as a plain string.
![Str Output Parser](image.png)

# JSON Output Parser
It is sends the output in json format. You can't enforce any scheme in here that is designed by the system

# Structured Output Parser
It helps extract structured JSON data from LLM responses based on predefined field schemas. It works by defining a list of fields that the model should return, ensuring the output follows a structured format.
Downside of it is that you can't do data validation, we can just tell in which structure we need data.

# Pydantic Output Parser
It uses pydantic models to enforce schema validation when processing LLM responses.

Why use it?
- Strict Schema Enforcemnet
- Type Safety
- Easy Validation
- Seamless Integration


Str --> String
JSON --> json-yes | schema-no
structured --> str_json-yes | validation-no
pydantic --> structured + Json validation