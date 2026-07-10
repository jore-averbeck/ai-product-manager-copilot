from src.routing.document_types import DocumentType
from llama_index.core import Settings


def classify_query(question: str) -> DocumentType:
    """
    Classifies user questions into PM relevant categories.
    """

    prompt = f"""
You are a query router for an AI Product Manager Copilot.

Classify the user question into exactly one category.

Categories:
- bug
- prd
- research
- feedback
- unknown

Rules:
- Return ONLY the category name.
- No explanation.

Question:
{question}

Category:
"""

    response = Settings.llm.complete(prompt)

    result = str(response).strip().lower()

    if "bug" in result:
        return DocumentType.BUG

    if "prd" in result or "requirement" in result or "feature" in result:
        return DocumentType.PRD

    if "research" in result or "paper" in result:
        return DocumentType.RESEARCH

    if "feedback" in result:
        return DocumentType.FEEDBACK

    return DocumentType.UNKNOWN