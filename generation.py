import os
from dotenv import load_dotenv
from google import genai
from src.vectorization import vectorizer
from src.retriever import mainretriever
from src.docloader import Mainloader
from src.chunking import Chunker

ml = Mainloader()
docs = ml.allfileloader()

ch = Chunker()
chunks=ch.recursiveoverlap(docs)
vc = vectorizer()
vector_db=vc.hfembedder(chunks)

mr = mainretriever()
load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

while True:
    question = input("Question: ").strip()
    
    if question.lower() in ["exit", "quit"]:
        print("Stopped")
    context = mr.Topkretriever(question, vector_db, 3)
    sysprompt=f'''
        You are a Senior AI model Advisor
        You have to give the response in more technical and exact response by using the context efficiently
        This is user query {question} and this is context {context} you have to give response in small General Explanation with some key important Details
    '''
    response = client.models.generate_content(
        model = "gemini-3.1-flash-lite",
        contents=sysprompt,
    )   
    print("\nGemini Response:\n")
    print(response.text)

