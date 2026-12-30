
# from dotenv import load_dotenv
import ollama
# import os

# load_dotenv()

# client = OpenAI(
#     api_key=os.getenv("LLM_API_KEY")
# )



# response = client.responses.create(
#     model="gpt-5-mini",
#     input="Explain SQL"
# )

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role":"system",
            "content":"You are a software Engineer explain it clearly whatevery user asked"

        },
        {
            "role": "user",
            "content": "Explain LLM in simple terms"
        }
    ]
)

print(response["message"]["content"])