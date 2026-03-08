def classify_structure(analysis: dict):
    token_count = analysis["token_count"]
    has_verb = analysis["has_verb"]
    has_subject = analysis["has_subject"]

    if token_count == 1:
        return "word"

    if has_verb and has_subject:
        return "sentence"

    if not has_verb:
        return "phrase"

    return "unknown"