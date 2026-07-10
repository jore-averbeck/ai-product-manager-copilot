from src.routing.document_types import DocumentType

from src.prompts.modes import (
    RESEARCH_MODE_PROMPT,
    PRODUCT_MODE_PROMPT,
    BUG_MODE_PROMPT,
    DEFAULT_MODE_PROMPT,
)


def get_prompt(document_type: DocumentType):

    if document_type == DocumentType.RESEARCH:
        return RESEARCH_MODE_PROMPT

    if document_type == DocumentType.PRD:
        return PRODUCT_MODE_PROMPT

    if document_type == DocumentType.FEEDBACK:
        return PRODUCT_MODE_PROMPT

    if document_type == DocumentType.BUG:
        return BUG_MODE_PROMPT

    return DEFAULT_MODE_PROMPT