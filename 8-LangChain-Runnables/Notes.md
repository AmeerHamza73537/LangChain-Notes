# Runnables

![alt text](image.png)
![alt text](image-1.png)

![Simple LLM APP.py](image-2.png)

![Simple LLM App through LLM CHAIN](image-3.png)

![Chains and their description](image-4.png)

Codebase becomes heavy
New AI Engineers facing difficulty in learning LangChain


jb onhon ne custom components bnaye tu check he nhi kia keh kya yeh ek dosre ke sath integrate kr paein gay or woh nhi kiye or phr onko integrate krwane keliye onhein custom code likhna para - chains bnanae keliye - jis se keh onka custom code bht heavy hogya



1. Unit of Work - You give it input, it process and gives output
2. Common Interface - invoke(), batch(), stream() it all have similar way for interacting and working due to Runnable
3. Multiple Runnable - Runnable 1 can interact with Runnable2 in a way that one can become the input of the other.
4. Runnable over Runnable - When you connect 2 or more runnables, they itself becomes one runnable --- R1+R2+R3 = R

![alt text](image-5.png)

![alt text](image-6.png)