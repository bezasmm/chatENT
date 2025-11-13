from langchain_openai import ChatOpenAI
from langchain_ollama import OllamaLLM
from . import prompt


# Extrait du VectorStore les parties utiles pour répondre à la question
def create_retrieved(vectorStore, question : str):
    """
    Extracts relevant parts of the VectorStore considering the question asked.
    """
    k_docs = 5
    # type de recherche pour avoir des documents
    retriever = vectorStore.as_retriever(search_type = "similarity",search_kwargs={"k": k_docs})
    retrieved = retriever.invoke(question)
    return retrieved


# Fonction qui convertit en format texte les documents jugés utiles par le retriever
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


# Donne le contexte (la sortie du Retriever) au llm choisi et dit que la question est un RunnablePassthrough (pas de modification appliquée)
def rag_chain (vectorStore, llmmodel : str, temp : float, question : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Main RAG chain, gives the context an question to the LLM. Returns a dictionnary with 'answer' and 'documents_used' keys.
    """
    retrieved = create_retrieved(vectorStore, question)      # appele la méthode de création du Retriever
    # Formater ces documents
    formatted_docs = format_docs(retrieved)
    prompt_template = prompt.custom()
    prompt_text = prompt_template.format(context=formatted_docs, question=question)
    if embeddingmodelserver == "openai":
        llm=ChatOpenAI(model=llmmodel, temperature=temp, api_key=openai_key)
        response = llm.invoke(prompt_text)
    if embeddingmodelserver == "ollama":
        ollama=OllamaLLM(base_url=ollamaClient, model=llmmodel, temperature=temp)
        response = ollama.invoke(prompt_text)
    # Retourner à la fois la réponse générée et les documents utilisés
    result = {"answer": response, "documents_used": retrieved}
    return result



def print_llm(rag_chain, question):
   """
   Prints in the terminal the answer and relevant splits.
   """
   answer, context = rag_chain.invoke(question) 
   print("\n -> ", question, "\n -> ", answer, "\n -> Documents utilisés : \n", context)



# ATTENTION : cette version n'utilise pas le serveur, elle change seulement le LLM et le modèle d'embedding
# utiliser client.generate(model="gemma2:27b", prompt=prompt, stream=False) pour se connecter