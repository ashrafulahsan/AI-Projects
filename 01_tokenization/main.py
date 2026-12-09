import tiktoken

enc = tiktoken.encoding_for_model("gpt-4")

text = "Hello, how are you today?"
tokens = enc.encode(text)

print(f"Text: {text}")
# [9906, 11, 1268, 527, 499, 3432, 30]
print(f"Tokens: {tokens}")
print(f"Tokens Decoded: {enc.decode([9906, 11, 1268, 527, 499, 3432, 30])}")