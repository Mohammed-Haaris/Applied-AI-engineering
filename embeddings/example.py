import ollama
import numpy as np

# brain or memory which already trained
knowledge = [
    "I am using chatgpt",
    "i am using chatgpt",
    "i am using chatgpt"
]

# an empty array to store the vector embeddings number from the brain or knowledge
knowledge_embeddings = []

# iterate through the each element as well.
# extracting everything by using ollama model to embed the text values from brain
for per_knowledge in knowledge:

    # process starts and provided parameter
    response_embedding = ollama.embed(
        model="nomic-embed-text",
        input=per_knowledge
    )

    # storing the embedding text inside the knowledge_embedding empty list or array
    knowledge_embeddings.append(response_embedding["embeddings"][0])
    # print("Embedded text values :",knowledge_embeddings[0])


user_query = "I am using chatgpt"

response = ollama.embed(
    model="nomic-embed-text",
    dimensions=768,
    input=user_query
)
user_query_embedded = response["embeddings"][0]

# print("value of responses vector: ",response["embeddings"][0])

#  an empty list or array to store the similar values of embeddings according to them
similarities = []

# iterating through each element to check the similarities and similarity values 
for knowledge_embed in knowledge_embeddings:

    # cosine formula using numpy library 
    similarity = np.dot(knowledge_embed, user_query_embedded ) / (np.linalg.norm(knowledge_embed) * np.linalg.norm(user_query_embedded))

    print("Similarity of every data: ",similarity)

    similarities.append(similarity)

print(similarities)

# checking highest similarities comparing with knowledge and user input

highest_similarity_value = max(similarities)
print(highest_similarity_value)

highest_similarity_index = similarities.index(highest_similarity_value)
print(highest_similarity_index)

# finally got the output
print("accurate embed value : ", knowledge[highest_similarity_index])