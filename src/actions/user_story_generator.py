from llama_index.core import Settings

from src.prompts.user_story_prompt import USER_STORY_PROMPT


def generate_user_story(context):

    prompt = USER_STORY_PROMPT.format(
        context_str=context,
        query_str="Generate a user story from this requirement."
    )

    response = Settings.llm.complete(prompt)

    return str(response)