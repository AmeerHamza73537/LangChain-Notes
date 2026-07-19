# STRUCTURED OUTPUT
Structured Output refers to the practice of having langugage models return responses in a well defined data format like JSON rather than free form text. This makes the model output easy to parse and work with programmatically.

![alt text](image.png)

Use Cases of it:
1. Data Extraction
2. API Building
3. Agents 


![TypeDict](image-1.png)


![alt text](image-2.png)

3 ways to make format
1. TypeDict
2. Pydantic
3. Json Schema

![When to use what?](image-3.png)
![Table of When to use what?](image-4.png)

Function calling tb chahiye hota hai jb apko structured output chahiye hota hai for function calls so jb apka agent kisi tools ko call krta tb yeh use hota hai
![above text description](image-5.png)

There are models that dont support strucctured output like TinyLLama and we have to put output parsers for them