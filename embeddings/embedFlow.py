

import ollama
# import numpy as np

conversation = [
    {
        "role":"Assistant",
        "content":"You are An AI assistant named Luthor you have to make them comfort and clarifiy their doubts and ideas as well. and give a clear solutions"
    }
]

while True:

    user_message = input("prompt: ")

    print("Running....")

    if user_message.lower() == "exit":
        break

    conversation.append({"role": "user", "content": user_message})

    response = ollama.chat(
        model="llama3.2:3b",
        messages=conversation
    )

    assistant_content = response["message"]["content"]

    conversation.append({"role": "assistant", "content": assistant_content})

    print("LuthorAI :", response["message"]["content"])


