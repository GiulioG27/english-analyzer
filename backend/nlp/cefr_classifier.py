from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import torch.nn.functional as F


class CEFRClassifier:

    def __init__(self, model_name):
        self.tokenizer= AutoTokenizer.from_pretrained(model_name)
        self.model=AutoModelForSequenceClassification.from_pretrained(model_name)

        self.labels=["A1","A2","B1","B2","C1","C2"]

    def predict(self,text):

        inputs=self.tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            padding=True
        )

        outputs=self.model(**inputs)
        logits= outputs.logits

        probs=F.softmax(logits,dim=1)

        confidence,predicted_class=torch.max(probs,dim=1)

        return {
            "level":self.labels[predicted_class.item()],
            "confidence":round(confidence.item(),3)
        }