import chromadb

client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_or_create_collection(
    name="green_ai_logs"
)

def store_interaction(
    prompt,
    response,
    carbon
):

    collection.add(

        documents=[
            f"""
            Prompt: {prompt}

            Response: {response}

            Carbon: {carbon}
            """
        ],

        ids=[
            str(collection.count() + 1)
        ]
    )

def search_similar_prompts(query):

    results = collection.query(

        query_texts=[query],

        n_results=3
    )

    return results["documents"][0]