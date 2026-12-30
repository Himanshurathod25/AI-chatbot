import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    """Simple keyword tokenizer; keeps the project lightweight and easy to run."""
    return re.findall(r"[a-zA-Z0-9]+", text.lower())


def retrieve_context(question: str, knowledge_base: list[dict], top_k: int = 4) -> list[dict]:
    """
    Rank knowledge-base entries by keyword overlap.
    This is a lightweight baseline retriever, not a semantic vector database.
    """
    query_tokens = set(tokenize(question))
    if not query_tokens:
        return []

    scored = []
    for item in knowledge_base:
        searchable = " ".join(
            [
                item.get("category", ""),
                item.get("question", ""),
                item.get("answer", ""),
                " ".join(item.get("keywords", [])),
            ]
        )
        tokens = tokenize(searchable)
        counts = Counter(tokens)
        score = sum(counts[token] for token in query_tokens)
        if score > 0:
            scored.append((score, item))

    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in scored[:top_k]]
