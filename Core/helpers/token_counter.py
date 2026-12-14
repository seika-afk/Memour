import tiktoken


def get_encoding():
    return tiktoken.get_encoding("cl100k_base")

def total_tokens(text):
    return len(get_encoding().encode(text))
