import torch
import torch.nn as nn
from transformers import AutoModel, AutoTokenizer

class StudyMoodClassifier(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.encoder = AutoModel.from_pretrained("distilbert-base-uncased", local_files_only=True)
        self.head = nn.Linear(768, 2)  # 0 = Distracted, 1 = Locked In

    def forward(self, input_ids: torch.Tensor, attention_mask: torch.Tensor) -> torch.Tensor:
        out = self.encoder(input_ids=input_ids, attention_mask=attention_mask)
        pooled = out.last_hidden_state.mean(dim=1)
        return self.head(pooled)

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased", local_files_only=True)
model = StudyMoodClassifier()
model.eval()

batch = tokenizer("Locked in finishing Lesson 98!", return_tensors="pt")
with torch.no_grad():
    logits = model(batch["input_ids"], batch["attention_mask"])
print("Logits shape:", logits.shape, "| Values:", logits.numpy().round(3))