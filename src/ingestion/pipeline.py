from llama_index.core.node_parser import SentenceSplitter


def get_transformations():
    return [
        SentenceSplitter(
            chunk_size=768,
            chunk_overlap=120
        )
    ]