from langchain_ollama import ChatOllama


def get_llm(model_name="gemma3:12b"):

    return ChatOllama(

        model=model_name,

        temperature=0.3,

        base_url="http://localhost:11434"
    )