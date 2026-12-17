from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")
text = "Bonjour Stacy, future AI Systems Engineer!"

tokens = tokenizer.tokenize(text)
encoded = tokenizer(text)

print("Tokens:", tokens)
print("Input IDs:", encoded["input_ids"])