# Text Splitting
Text Splitting is the process of breaking large chunks of text(like articles, PDFs, HTML Pages, or books) into smaller manageable pieces(chunks) that an LLM can handle effectively.

- Overcoming Model Limitations:
Many embeddings models and language models have maximum input size constraints. Splitting allows us to process documents that would otherwise exceed these limits.

It improves nearly every LLM powered tasks. ![Tasks](image.png)

- Optimizing Computational Resources:
Working with smaller chunks of text can be more memory efficient and allow for better parallelization of processing tasks.

![Types of Text Splitter](image-1.png)

# Length Based Text Splitting:
Here, we decide the length of the chunks of the text after splitting.
like you can decide the size of each chunk will be 100 characters.

![example](image-2.png)

- Advantages --> It is easy
- Disadvantages --> It don't care about linguistic structure, grammer, semantic meaning.

Because of which, it is not much used.

# Text Structured Based Text Splitting
It first try to make splits on the based on paragraphs, oski basis per na bney tu phr woh try krta sentences ki base per or os per bhi na tu woh words ki base per try krta or agr woh bhi na ho tu phr woh character lveel per jata or text splitting krta
It is the one of the most used one.

# Document Structured Based Text Splitter
![Separators](image-3.png)
Same as text based but the separators are different.
Also, for code, we also import and add language mentioning what type of language we are splitting. ![alt text](image-4.png)

# Semantic Meaning Based Text Splitter
![alt text](image-5.png)
Here, you split based on the semantic meaning, which means that we split the text based on the meaning of the text.
Comparison is made between lines here. It is kind of a new concept here.
![Code 0](image-8.png)
![Code 1](image-6.png)
![Code 2](image-7.png)
![Code 3](image-9.png)

# TRY chunkviz.up.railway.app when you try recaping it