import torch
from transformers import AutoModel, AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased", local_files_only=True)
model = AutoModel.from_pretrained("distilbert-base-uncased")
model.eval()

inputs = tokenizer("AI engineering is power.", return_tensors="pt")
with torch.no_grad():
    outputs = model(**inputs)

print("Hidden state shape:", outputs.last_hidden_state.shape)