from xml.dom.minidom import DocumentType


def select_mode(nodes):
    """
    Entscheidet anhand der Metadata, welchen Prompt-Modus wir nutzen.
    """

    if not nodes:
        return "default"

    types = [node.metadata.get("type") for node in nodes if node.metadata]

    if "bug_report" in types:
        return "bug"

    if "product_spec" in types:
        return "product"

    if "research_paper" in types:
        return "research"
    
    if "questions" in query:
        return DocumentType.PM_QUESTIONS

    if "user story" in query:
        return DocumentType.USER_STORIES

    return "default"