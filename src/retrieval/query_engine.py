from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.response_synthesizers import (
    get_response_synthesizer,
    ResponseMode,
)


def get_query_engine(
    retriever,
    prompt
):

    synthesizer = get_response_synthesizer(
        response_mode=ResponseMode.COMPACT,
        text_qa_template=prompt,
    )

    query_engine = RetrieverQueryEngine.from_args(
        retriever=retriever,
        response_synthesizer=synthesizer,
    )

    return query_engine