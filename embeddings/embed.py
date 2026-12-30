import ollama

response = ollama.embed(
    model="nomic-embed-text",
    input="Mohammed Haaris"
)

embeddingsvalue = response["embeddings"][0]

print("Number of Embeddings value: ", len(embeddingsvalue))
print("first 10 values: ", embeddingsvalue[0:10])
