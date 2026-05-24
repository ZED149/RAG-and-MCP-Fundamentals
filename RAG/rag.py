
import chromadb
import re
import fitz
import anthropic
import os
from dotenv import load_dotenv

load_dotenv(".env")

api_key = os.getenv("ANTHROPIC_API_KEY", "")

anthropic_client = anthropic.Client(api_key=api_key)

# chunk by section
def chunk_by_section(document_text):
    # Detect which heading style this document uses
    if re.search(r'Question \d+:', document_text):
        pattern = r'(?=Question \d+:)'
    elif re.search(r'Part \d+:', document_text):
        pattern = r'(?=Part \d+:)'
    else:
        # Fallback: treat whole document as one chunk
        return [document_text.strip()] if len(document_text.strip()) > 1000 else []

    chunks = [c.strip() for c in re.split(pattern, document_text) if c.strip()]
    return [c for c in chunks if len(c) > 1000]  # filter TOC entries


chroma_client = chromadb.Client()
collection = chroma_client.create_collection(name="my_collection")

indexs = [1,2,3,4,5]
ids = 0
for index in indexs:
    document = ''
    with fitz.open(f"document{index}.pdf") as pdf:
        for page in pdf:
            document += page.get_text()
    chunks = chunk_by_section(document)
    for chunk in chunks:
        collection.add(
            ids=f'chunk_{ids}',
            documents=[chunk]
        )
        ids += 1

query = "Intelligent Tutoring System (ITS)"

results = collection.query(query_texts=[query], n_results=3)
retrieved_chunks = "\n\n".join(results['documents'][0])

MESSAGES = []
user_messages = {
    "role": "user",
    "content": [
        {
        "type": "text",
        "text": f"""Use ONLY the context below to answer the question. 
        
Context:
{retrieved_chunks}

Question: {query}"""
        }
    ]
}
MESSAGES.append(user_messages)

params = {
    "model": "claude-sonnet-4-6",
    "max_tokens": 1024,
    "messages": MESSAGES
}

reponse = anthropic_client.messages.create(**params)

print(reponse)