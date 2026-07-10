import src.config.settings

from src.ingestion.pdf_loader import load_documents
from src.indexing.index_builder import build_indexes

from src.routing.document_classifier import classify_document
from src.routing.query_router import classify_query
from src.routing.prompt_router import get_prompt

from src.retrieval.query_engine import get_query_engine

from src.actions.user_story_generator import generate_user_story


def main():

    print("Loading documents...")

    documents = load_documents()

    print("\nClassifying documents...")

    # -----------------------------
    # Classify each document
    # -----------------------------

    for doc in documents:

        document_type = classify_document(doc.text)

        doc.metadata["type"] = document_type.value

        print(
            f"- Document classified as: {document_type.value}"
        )

    # -----------------------------
    # Build one index per document type
    # -----------------------------

    indexes = build_indexes(documents)

    print(
        f"\n[DEBUG] Available indexes: {list(indexes.keys())}"
    )

    print("\nIndexes ready.")

    # -----------------------------
    # Chat loop
    # -----------------------------

    while True:

        question = input("\nQuestion: ")

        if question.lower() in ["exit", "quit"]:
            break

        # -----------------------------
        # Route the query to the correct document type
        # -----------------------------

        query_type = classify_query(question)

        print(
            f"\n[DEBUG] Query routing: {query_type.value}"
        )

        if query_type.value not in indexes:

            print(
                f"[WARN] No index found for '{query_type.value}'."
            )

            continue

        prompt = get_prompt(query_type)

        retriever = indexes[
            query_type.value
        ].as_retriever(
            similarity_top_k=3
        )

        query_engine = get_query_engine(
            retriever=retriever,
            prompt=prompt,
        )

        response = query_engine.query(question)

        print("\nAnswer:\n")
        print(response)

        # ==================================================
        # AI Product Manager Copilot Actions
        # ==================================================

        if query_type.value == "prd":

            print("\n" + "=" * 60)
            print("🤖 AI Product Manager Copilot")
            print("=" * 60)

            print(
                """
Suggested Next Actions:

1. Generate User Story
2. Continue chatting
"""
            )

            selection = input("Selection: ").strip()

            if selection == "1":

                user_story = generate_user_story(
                    str(response)
                )

                print(
                    "\nGenerated User Story:\n"
                )

                print(user_story)


if __name__ == "__main__":
    main()