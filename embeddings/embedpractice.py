import ollama
import numpy as np


inputone = "Hey Haaris How are you...?"
inputtwo = "Yeah i am Fine Haaris how about you....?"

responseone = ollama.embed(
    model="nomic-embed-text",
    input=inputone
)["embeddings"][0]

responsetwo = ollama.embed(
    model="nomic-embed-text",
    input=inputtwo
)["embeddings"][0]


responsethree = ollama.embed(
    model="nomic-embed-text",
    input="Mohammed Haaris"
)["embeddings"][0]

#cosine similarity
checksimilarity = np.dot(responseone , responsetwo) / (np.linalg.norm(responseone) * np.linalg.norm(responsetwo))


print(checksimilarity) #check the similarity between the response one and response two

#output of the every responses
print("dimension number :" , len(responseone))
print("dimension number :" , len(responsetwo))
print("dimension number :", len(responsethree))