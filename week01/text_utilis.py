import re
REFUSAL_MARKERS = ("i can't", "i cannot", "i'm sorry", "i am unable")


def normalize_output(text: str) -> str:
    """Strip the edges and collapse runs of whitespace into single spaces."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return re.sub(r"\s+", " ", text).strip()


def contains_refusal(text: str) -> bool:
    """Return true is text looks like a model refusal."""
    lowered = normalize_output(text).lower()
    return any(marker in lowered for marker in REFUSAL_MARKERS)


def word_count(text: str) -> int:
    """"Count words after normalizing whitespace"""
    cleaned = normalize_output(text)
    return len(cleaned.split(" ")) if cleaned else 0