
import os
from dotenv import load_dotenv
from groq import Groq

from data_loader import load_dataset
from embeddings import create_embeddings
from vector_store import create_vector_store, search_vector_store

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(api_key=api_key)

documents, metadata = load_dataset()

embeddings = create_embeddings(documents)
index = create_vector_store(embeddings)



def get_relevant_documents(question):
    query_embedding = create_embeddings([question])[0]

    indices, distances = search_vector_store(
        index, query_embedding, top_k=30
    )

    results = []

    for i in indices:
        if i != -1:
            results.append(documents[i])

    print("\n--- RETRIEVED DOCUMENTS ---")
    for doc in results:
        print(doc)
        print("--------------------------")

    return results



def generate_answer(question):
    context = get_relevant_documents(question)

    if not context:
        return "I could not find this information in the provided dataset."

    
    prompt = f"""
You are a KL University FAQ chatbot.

Answer using ONLY the information in the provided context.

Instructions:
1. Read all retrieved documents carefully.
2. Include all relevant information from the context.
3. For questions about UG and PG programs, list every
   program mentioned in the context.
4. Organize programs into clear categories where possible.
5. Do not mention programs that are not in the context.
6. Do not invent or assume information.
7. If the information is unavailable, reply exactly:
   I could not find this information in the provided dataset.

Context:
{context}

Question:
{question}

Answer:
"""
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    while True:
        question = input("\nAsk about KL University (type exit to stop): ")

        if question.lower() == "exit":
            break

        print("\nChatbot:", generate_answer(question))
