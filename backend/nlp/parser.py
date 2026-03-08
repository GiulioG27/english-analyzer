import spacy

nlp = spacy.load("en_core_web_sm")

def analyze_text_structure(text: str):
    doc = nlp(text)

    tokens = [token.text for token in doc]
    token_count = len(tokens)

    has_verb = any(token.pos_ in ("VERB","AUX") for token in doc)
    has_subject = any(token.dep_ in ("nsubj", "nsubjpass") for token in doc)

    return {
        "token_count": token_count,
        "has_verb": has_verb,
        "has_subject": has_subject
    }
