from collections import defaultdict
from llama_index.core import VectorStoreIndex


def build_indexes(documents):

    grouped_docs = defaultdict(list)

    for doc in documents:
        doc_type = doc.metadata.get("type", "unknown")
        grouped_docs[doc_type].append(doc)

    indexes = {}


    for doc_type, docs in grouped_docs.items():
        print(f"[DEBUG] Baue Index für: {doc_type} ({len(docs)} docs)")
        indexes[doc_type] = VectorStoreIndex.from_documents(docs)

    return indexes