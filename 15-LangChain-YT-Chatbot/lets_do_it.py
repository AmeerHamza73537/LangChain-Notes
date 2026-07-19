from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os
from langchain_community.embeddings import HuggingFaceEmbeddings
load_dotenv()
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate

# Step 1-a Indexing(Document Ingestion) the YouTube video transcript
video_id = "YOUR_VIDEO_ID"  # Replace with the actual YouTube video ID

try:
    # If you dont care which language, this returns the best one
    transcript_list = YouTubeTranscriptApi.get_transcript(video_id, language=['en'])
    # Flatten it to the best one
    # Run loop to get the whole video transcript in 1 single line rather than in chunks
    transcript = " ".join(chunk["text"] for chunk in transcript_list)
    print(transcript)
except TranscriptsDisabled:
    print("No Captions available for this video.")

# Step 1-b Dividng the text into chunks using Text Splitter
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = splitter.split_text(transcript)

# Step 1c & 1d - Converting the chunks into vectors and storing them in a vector database
embeddings = HuggingFaceEmbeddings(model_name="sentence_transformers/all-MiniLM-L6-v2")
vector_store = FAISS.from_documents(chunks, embeddings)

# Step 2 - Retrieval
retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k":4})
# retriever.invoke('What is deep mind?')

# Step 3 - LLM
llm = ChatGroq(model="groq/llama2-7b-chat", api_key=os.environ.get("GROQ_API_KEY"))

prompt = PromptTemplate(
    template="""
    You are a helpful assistant that answers questions based on the context provided. Use the context to answer the question. If the answer is not contained within the context, say "I don't know".
    {context}
    Question: {question}
""",
input_variables=['context', 'question']
)

question = "Is topic of aliens discussed in this video?"
retrieved_docs = retriever.invoke(question)
# Merged the whole context from the retrieved documents into a single string to pass to the LLM
context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)

final_prompt = prompt.invoke({"context": context_text, "question": question})
# Step 4 - Generate the answer using the LLM
answer = llm.invoke(final_prompt)
print(answer.content)



