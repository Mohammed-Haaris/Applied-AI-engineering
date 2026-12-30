import ollama 
import numpy as np

knowledge_LLM =  [
    "I am Mohammed Haaris",
    "I am Mohammed jaseer",
    "I am Raiza Afrin",
    "My mom has to study for engineering",
    "I will be there in a minute",
    "Hey haaris how are you...?"
    "How is the day going",
    "There are multiple string in this knowledge database",
    "Gugan is my friend"
]


embed_knowledge_llm = []


for perKnowledge in knowledge_LLM:

    response= ollama.embed(
        model="nomic-embed-text",
        input= perKnowledge,
        dimensions=768,
    )

    embed_knowledge_llm.append(response["embeddings"][0])

    print(embed_knowledge_llm)

user_query = "the text must be a array "

user_query_llm = ollama.embed(
    model="nomic-embed-text",
    input= user_query,
    dimensions=768
)["embeddings"][0]

similarities = []    

for perKnowledge in embed_knowledge_llm:

    similarity = np.dot(perKnowledge, user_query_llm) / (np.linalg.norm(perKnowledge) * np.linalg.norm(user_query_llm))

    print("The similarity between the llm :",similarity)

    similarities.append(similarity)


high_similarity_value = max(similarities)
print("The high similarity value of which shows the maximum",high_similarity_value)


high_index_similarity = similarities.index(high_similarity_value)
print("the index number of similarity values is:",high_index_similarity)


print("The value of the array is : ", knowledge_LLM[high_index_similarity])