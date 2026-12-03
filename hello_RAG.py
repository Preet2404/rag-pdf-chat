import ollama 

context = """
RAG stands for Retrieval-Augmented Generation. It is a technique where a system first retrieves relevant text from a document collection, then gives that text to a language model so it can answer using that information.
"""

question = "What does RAG Stands for, and how does it work?"

prompt = f"""Answer the question using ONLY the context below. If the answer is not in the context, say "I don't know."

Context:
{context}

Question: {question}"""


response = ollama.chat(
    model = "llama3.2:3b",
    messages = [{"role": "user", "content" : prompt}],
)

print(response)
print("-" * 40)
print(response["message"])
print("-" * 40)
print(response["message"]["content"])

print(response["message"]["content"])