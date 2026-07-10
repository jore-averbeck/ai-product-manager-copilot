from llama_index.core import Settings

from src.routing.document_types import DocumentType
from src.routing.classifier_prompt import CLASSIFIER_PROMPT


def classify_document(text: str) -> DocumentType:

    prompt = CLASSIFIER_PROMPT.format(
        context_str=text[:5000]
    )

    response = Settings.llm.complete(prompt)

    result = response.text.strip().lower()

    try:
        return DocumentType(result)
    except ValueError:
        return DocumentType.UNKNOWN