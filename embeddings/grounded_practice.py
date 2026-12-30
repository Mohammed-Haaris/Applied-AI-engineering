
import ollama

conversation=[
    {
        "role":"system",
        "content":"You are a ai system name luthor AI. here your role is to response to every user as well. the context will be provided for you use the context and reply to them, do not hallucinate yourself if the context is not matchable give a reply that no information provided."
    }
]

def ollama_chat_grounded():

    while True:

        ask_username = input("Please enter your username: ")

        print("welcome ",ask_username)

        conversation.append({"role":"user", "content":ask_username})

        if user_question.lower() == "exit":
            break 

        user_question = input("Now you can ask your question here : ")

        response = ollama.chat(
            model="ollama3.2:3b",
            messages=conversation
        )

        print(response["message"]["content"])

        conversation.append({"role":"system", "content":response["message"]["content"]})

#     context = "Luthor AI is built using Python and React.js"

#     user_query = "Question for luthorcorp"
#     response = ollama.chat(
#         model="llama3.2:3b",
#         messages=[{
#             "role":"system",
#             "content":"You are luthor AI used to speak with humans give a polite reply with truth use the context to reply them. if the context is  not matching your requirement inform them that we dont have such a information for this question"
#         },{
#             "role":"user",

#             "content":f"""
#                 context:{context}

#                 user_question:{user_query}
#             """
    #         }qe2w
#     )

# print("response LUTHOR AI :", response["message"]["content"])