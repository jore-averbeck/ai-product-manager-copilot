from llama_index.core import SimpleDirectoryReader


def load_documents():
    documents = SimpleDirectoryReader(
        "data/docs"
    ).load_data()

    for doc in documents:
        doc.metadata = {
            "source": "pdf",
            "type": "research", 
            "domain": "ai_research"
        }

    return documents