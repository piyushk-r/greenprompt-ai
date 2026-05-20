from utils.chroma_logger import (
    search_similar_prompts
)

def retrieve_context(query):

    results = search_similar_prompts(
        query
    )

    context = "\n".join(results)

    return context