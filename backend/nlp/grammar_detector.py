import spacy

nlp=spacy.load("en_core_web_sm")

def is_present_continuous(doc):
    for token in doc:
        if token.tag_== "VBG":
            for child in token.children:
                if child.lemma_ =="be":
                    return True
    return False

def is_present_perfect(doc):
    for token in doc:
        if token.tag_=="VBN":
            for child in token.children:
                if child.lemma_=="have":
                    return True
    return False


def is_passive(doc):
    for token in doc:
        if token.tag_=="VBN":
            for child in token.children:
                if child.lemma_=="be":
                    return True
    return False

def is_past_simple(doc):
    for token in doc:
        if token.tag_ == "VBD":
            return True
    return False

def detect_grammar(doc):
    doc=nlp(doc)
    patterns = []

    if is_present_continuous(doc):
        patterns.append("present continuous")

    if is_present_perfect(doc):
        patterns.append("present perfect")

    if is_passive(doc):
        patterns.append("passive voice")

    if is_past_simple(doc):
        patterns.append("past simple")

    return patterns