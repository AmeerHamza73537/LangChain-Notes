from langchain_community.document_loaders.web_base import WebBaseLoader

url='http://google.com'
loader = WebBaseLoader(url)
docs = loader.load()

print(len(docs))
print(docs[0].page_content)