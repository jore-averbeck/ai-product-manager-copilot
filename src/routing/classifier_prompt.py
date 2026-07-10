from llama_index.core import PromptTemplate


CLASSIFIER_PROMPT = PromptTemplate(
"""
You are a document classifier.

Classify the document into EXACTLY ONE of these categories:

research
prd
feedback
bug
meeting
unknown

Rules:
- Respond with ONLY one word.
- No explanation.
- No punctuation.

Context:
---------------------
{context_str}
---------------------

Answer:
"""
)