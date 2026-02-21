import os
from langchain_ollama import ChatOllama

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

llm = ChatOllama(model="llama3.2")

question=input("Enter the question")
response=llm.invoke(question)
print(response)