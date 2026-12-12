import tiktoken

encoding= tiktoken.get_encoding("cl100k_base")

def total_tokens(text):
    return len(encoding.encode(text))
