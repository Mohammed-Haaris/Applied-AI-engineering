import ollama

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    },
    {
        "role": "user",
        "content": "My name is Haaris."
    }
]

response = ollama.chat(
    model="llama3.2:3b",
    messages=messages
)

print("First response:")
print(response["message"]["content"])


messages.append({
    "role": "assistant",
    "content": response["message"]["content"]
})

messages.append({
    "role": "user",
    "content": "What is my name?"
})

print("\nMessages being sent:")
print(messages)

response = ollama.chat(
    model="llama3.2:3b",
    messages=messages
)

print("\nSecond response:")
print(response["message"]["content"])