# RAG
RAG is a technique that combines information retrieval with language generation, where a model retrieves documents from a knowledge base and then uses them as context to generate accurate and grounded responses.

Benefits of using RAG:
1. Use of upto date information
2. Better privacy
3. No limit of document size

![RAG](image.png)
![Document Loader](image-1.png)

# Document Loaders
These are used to load data from various sources into a standardized format(usually as Document objects), which can then be used for chunking, embedding, retrieval and generation.
LangChain team decides to create a standard format so that whenever a document is pulled, it always comes in a standard format.

Document(
    page_content="The actual text content",
    metadata={"source":"filename.pdf", ...}
)

- Types of Document Loaders
1. TextLoader
2. PyPDFLoader
3. WebBaseLoader
4. CSVLoader

# Text Loader
It is a simple and commonly used document loader in LangChain that reads plain text(.txt) files and converts them into LangChain document objects.
- Use Case:
    Ideal for loading chat logs, scraped text, transcripts, code snippets, or any plain text data into a langchain piepline.
- Limitations
    Works only with .txt files

# PyPDF Loader
It is a document loader used to load content from PDF files and convert each page into a Document object.
- Limitations:
    It uses the PyPDF library under the hood - not great with scanned PDFs or complex layouts.

![Different PDF loaders](image-2.png)

# Directory Loader
It lets you load multiple documents from a directory or folder of files.
![alt text](image-3.png)
It works with all the loaders.

# Load vs Lazy Load
![alt text](image-4.png)

# Web Base Loader
It is used to load and extract text content from web pages(URLs).
It uses BeautifulSoup under the hood to parse HTML and extract visible text.
- When to use:
    For Blogs, news articles, or ublic websites where the content is primarily text-based and static.
- Limitations:
    Does not handle JS heavy pages well(use SeleniumURLLoader for that)
    Loads only static content(what's in the HTML, not what loads after the page renders).

# CSV Loader
It is used to load CSV files into LangChain document objects - one per row, by default.
