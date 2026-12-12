from chromadb.utils import embedding_functions

ef = embedding_functions.DefaultEmbeddingFunction()

print(ef.max_tokens())
