import ollama
import numpy as np

response = ollama.embed(
    model="nomic-embed-text",
    input="I am Mohammed Haaris"
)["embeddings"][0]

responsetwo = ollama.embed(
    model="nomic-embed-text",
    input="I am Mohammed Haaris"
)["embeddings"][0]

# to check the similarity of the both inputs that to predict the similarity of the text and words of its embeddings
similarity = np.dot(response , responsetwo) / (np.linalg.norm(response) * (np.linalg.norm(responsetwo)))

print("Text 1 dimensions:", len(response)) #make sure the dimension of the full embeddings number
print("Text 2 dimensions:", len(responsetwo)) #make sure the dimension of the full embeddings number as well

print(response) #print the full embeddings number of the input
print(responsetwo)  #print the full embedding number of the input
