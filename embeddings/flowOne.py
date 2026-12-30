import ollama 
import numpy as np

# knowledge or data given to change to embeddings to compare and get the similarity points or numerical values
texts = [  
    "I am building Luthor AI",
    "I love learning React and backend development and love to vectorization",
    "The weather is very hot today and i am working with vectors",
    "I want to create my own AI assistant with 2 number of vectors"
    ]

# set a list or array to store the embeddings values which helps to compare the values
embeddings = []

# using to generate the embedding values using the model of ollama named
# model used for embeddings: nomic-embed-text
for text in texts:

    responses = ollama.embed(
        model="nomic-embed-text",
        input=text,
        dimensions=768
    )

    # inserting the embedded texts from the texts list into the embeddings list or array
    embeddings.append(responses["embeddings"][0])

# # to check every value of embedded text
# looping to get every text for a clear clarification
for index, text in enumerate(texts):
    print("text :", text)

    print("Embeddings :" , embeddings[index])

# user's new query 
# here we are comparing the user query and already given knowledge vectors
# checking the every 768 high dimension numbers which are embedded already was compared to the
# user query
user_query_input = "what is the relationship between the ai and ml"

query_response  = ollama.embed(
    model="nomic-embed-text",
    input=user_query_input
)

# taking the embedded value from the user query after embedded using ollama embedded
query_embeddings = query_response["embeddings"][0]

# looping through already given knowledge and comparing every element of embeddings list with user query and 
#  taking the value similarity using cosine formula of linear algebra
similarities = []

for embedding in embeddings:

    similarity = np.dot(query_embeddings, embedding) / (np.linalg.norm(query_embeddings) * np.linalg.norm(embedding))

    similarities.append(similarity)

highest_similarity = max(similarities)


highest_index = similarities.index(highest_similarity)



print("at last output from the texts array by using highest index :", texts[highest_index])

ranked_similarities = sorted(similarities, reverse=True)

print("Ranked Similar values of vector embeddings :", ranked_similarities)


results = []

for text, embedding in zip(texts, embeddings):

    similarity = np.dot(query_embeddings, embedding) / (
        np.linalg.norm(query_embeddings) * np.linalg.norm(embedding)
    )

    results.append((text, similarity))

ranked_results = sorted(
    results,
    key=lambda item: item[1],
    reverse=True
)

# implementing top k for best search result which means a part in semantic search result
k = 2
top_k_values = ranked_results[:k]

# creating a array or list to store the text value inside this array or list
texts_retrieved = []

for per_top_k_values in top_k_values:
    texts_retrieved.append(per_top_k_values[0])

# creating context
# joining the text inside the array
context = ".\n".join(texts_retrieved)

# output of the joined string
print("Context provided to LLM :",context)

LLM_responses = ollama.chat(
    model="llama3.2:3b",
    messages=[{
        "role":"system",
        "content":"You are an AI System named LUTHOR AI now you are going to reply clearly for user's query by using user's provided message and context as well. speak clearly and response as well."
    },
    {
        "role":"user",
        "content":f"""
            Context:
            {context}

            User Question:
            {user_query_input}
            """
    }]
)

print("Luthor AI: ",LLM_responses["message"]["content"])
#generate it as a embeddings or vectors value of every text, numbers or images as well. 
# used to create vector values to compare and give a accurate prediction as well.
