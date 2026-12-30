
# import ollama
import pyfetch

# respone = ollama.chat(
#     model="llama3.2:3b",
#     messages=[
#         {
#             "role": "system",
#              "content":"You are a simple human understanding AI assistance need to give a proper response without sugarcoating to the human response"
#         },
#         {
#             "role":"user",
#             "content": "What is meant by AI..? what is the merit and demerit of AI"
#         }
#     ]
# )

# print(respone["message"]["content"])

show_my = pyfetch.show_my_name("Mohammed Haaris")

print(show_my)





