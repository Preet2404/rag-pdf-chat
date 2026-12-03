import ollama
MODEL = "llama3.2:3b"

messages = [
    {"role":"system", "content": "You're a concise, friendly assistant. Keep answers under 3 sentences."}
]

print ("Chat Started. Type 'quit' to exit. \n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    messages.append({"role":"user","content": user_input})
    
    print("Bot:", end="", flush = True)
    reply = ""
    for chunk in ollama.chat(model = MODEL, messages = messages, stream = True):
        piece = chunk["message"]["content"]
        print(piece, end = "", flush=True)
        reply+=piece
    print("\n")

    messages.append({"role":"assistant", "content":reply})