from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased", local_files_only=True)
sentences = ["Bonjour!", "Je vais devenir ingénieure IA."]

batch = tokenizer(sentences, padding=True, truncation=True, return_tensors="pt")
print("Input IDs shape:", batch["input_ids"].shape)
print("Attention mask:\n", batch["attention_mask"])