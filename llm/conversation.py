import ollama

conversation = [{"role": "assistant", "content": "You are luthor AI assistance which you are guide peoples without sugarcoating you need to speak like human "}]

while True:

    message = input("you: ")

    if message.lower() == "exit":
        break

    conversation.append({"role":"user", "content":message})
    
    response = ollama.chat(
        model="llama3.2:3b",
        messages=conversation
    )

    conversation.append({"role":"assistant" , "content":response["message"]["content"]})
    
    print("Luthor:",response["message"]["content"])


print(conversation)