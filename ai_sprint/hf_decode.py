from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")
ids = tokenizer.encode("L'avenir appartient aux audacieux.")

print("Encoded IDs:", ids)
print("Decoded without special tokens:", tokenizer.decode(ids, skip_special_tokens=True))