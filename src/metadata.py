import os
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_ollama import OllamaLLM
from langchain_core.runnables import RunnablePassthrough
from langchain import hub
from langchain_core.output_parsers import StrOutputParser
import warnings
import numpy as np
from langchain.embeddings.base import Embeddings
from ollama import Client

warnings.filterwarnings("ignore", category=UserWarning, module="langsmith.client")

# Fonction principale :  retourne le vectorstore avec les nouvelles métadonnées pour le retriever

def vectorstore_for_retriever(vectorstorepath : str, splits : list, llmmodel : str, embedding_model : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Creates the VectorStore ready for the retriever.
    """
    if embeddingmodelserver == "openai":
        if not os.environ.get("OPENAI_API_KEY"):
            os.environ["OPENAI_API_KEY"] = openai_key
        embedding_function = OpenAIEmbeddings(model=embedding_model)
        splits = modify_metadata_auto(splits, embedding_function, llmmodel, embeddingmodelserver, ollamaClient, openai_key)
    if embeddingmodelserver == "ollama":
        embedding_function = OllamaEmbeddings(model=embedding_model, client=Client(host=ollamaClient))
    vectorstore_for_retriever = make_vectorstore( vectorstorepath, splits, embedding_function)
    return vectorstore_for_retriever

# Ajout des mots-clé et du titre par méthode RAG sur le fichier 

def modify_metadata_auto(splits : list, embedding_function, llmmodel, embeddingmodelserver, ollamaClient, openai_key):
    """
    Adds metadata to the splits: keywords and title.
    """
    vectorstore = FAISS.from_documents(documents=splits, embedding=embedding_function)
    mots_cles = RAG_keywords(vectorstore, llmmodel, embeddingmodelserver, ollamaClient, openai_key)
    titre = RAG_titre(vectorstore, llmmodel, embeddingmodelserver, ollamaClient, openai_key)
    for split in splits:
        split.metadata["Keywords"] = mots_cles  
        split.metadata["Titre"] = titre      
    return splits

def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

def RAG_keywords(vs, llmmodel, embeddingmodelserver, ollamaClient, openai_key):
    """
    RAG chain generating keywords for the document.
    """
    retriever = vs.as_retriever()  
    prompt = hub.pull("rlm/rag-prompt")  
    if embeddingmodelserver == "openai":
        llm=ChatOpenAI(model=llmmodel, api_key=openai_key)
    if embeddingmodelserver == "ollama":
        llm=OllamaLLM(base_url=ollamaClient, model=llmmodel)
    parser = StrOutputParser()
    if embeddingmodelserver == "ollama":
        rag_chain = (
            {"context": retriever | format_docs, "question": "En considérant le document dans son intégralité, donne moi 10 mots-clé au format '['Mot clé 1', 'Mot clé 2']'. Ces mots clés peuvent comporter deux ou trois mots, mais l'expression résultante doit être révélatrice des titres (sommaire, table des matières ou ordre du jour) et des sujets récurrents du document. Ta réponse comportera exclusivement les mots-clé au format spécifié."}
            | prompt
            | llm
            | parser
        )
        answer = rag_chain.invoke()
        return answer
    if embeddingmodelserver == "openai":
        question = "En considérant le document dans son intégralité, donne moi 10 mots-clé au format '['Mot clé 1', 'Mot clé 2']'. Ces mots clés peuvent comporter deux ou trois mots, mais l'expression résultante doit être révélatrice des titres (sommaire, table des matières ou ordre du jour) et des sujets récurrents du document. Ta réponse comportera exclusivement les mots-clé au format spécifié."
        rag_chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | llm
            | parser
        )
        answer = rag_chain.invoke(question)
        return answer

def RAG_titre(vs, llmmodel, embeddingmodelserver, ollamaClient, openai_key):
    """
    RAG chain generating the title of the document.
    """
    retriever = vs.as_retriever()  
    prompt = hub.pull("rlm/rag-prompt")   
    if embeddingmodelserver == "openai":
        llm=ChatOpenAI(model=llmmodel, api_key=openai_key)
    if embeddingmodelserver == "ollama":
        llm=OllamaLLM(base_url=ollamaClient, model=llmmodel)
    parser = StrOutputParser()
    if embeddingmodelserver == "ollama":
        rag_chain = (
            {"context": retriever | format_docs, "question": "Donne-moi le titre de ce document, qui se trouve en général sur la première page, avec peut-être une police particulière. Ta réponse devra comporter uniquement le titre du document."}
            | prompt
            | llm
            | parser
        )
        answer = rag_chain.invoke()
        return answer
    if embeddingmodelserver == "openai":
        question = "Donne-moi le titre de ce document, qui se trouve en général sur la première page, avec peut-être une police particulière. Ta réponse devra comporter uniquement le titre du document."
        rag_chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | llm
            | parser
        )
        answer = rag_chain.invoke(question)
        return answer


# Création d'un vectorstore à partir des splits modifiés

def make_vectorstore(vectorstorepath : str, splits : list, embedding_function):
    """
    Create the VectorStore using the splits and a chosen embedding function.
    """
    vectorstore = FAISS.from_documents(documents=splits, embedding=embedding_function)
    vectorstore.save_local(folder_path = vectorstorepath)


# Accéder au vectorstore ainsi créé

def getVectorStore(vectorstorepath : str, embedding_model : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Returns the existing VectorStore.
    """
    if embeddingmodelserver == "openai":
        if not os.environ.get("OPENAI_API_KEY"):
            os.environ["OPENAI_API_KEY"] = openai_key
        return FAISS.load_local(folder_path=vectorstorepath, embeddings=OpenAIEmbeddings(model=embedding_model), allow_dangerous_deserialization=True)
    if embeddingmodelserver == "ollama":
        embedding_function = OllamaEmbeddings(model=embedding_model, client=Client(host=ollamaClient))
        return FAISS.load_local(folder_path=vectorstorepath, embeddings=embedding_function, allow_dangerous_deserialization=True)
    

class OllamaEmbeddings(Embeddings):
    def __init__(self, model: str, client):
        self.model = model
        self.client = client
    
    def embed_documents(self, documents):
        """
        Encodes a list of documents into embeddings using Ollama.
        """
        embeddings = []
        for doc in documents:
            embedding = self.client.embed(model=self.model, input=doc)["embeddings"]
            embeddings.append(embedding)

        # Convertir la liste d'embeddings en un tableau numpy à 2 dimensions
        embeddings_array = np.array(embeddings)
        if len(embeddings_array.shape) >= 3 :
            embeddings_array = np.squeeze(embeddings_array)
        if len(embeddings_array.shape) == 1 :
            embeddings_array = np.expand_dims(embeddings_array, 1)
        #assert len(embeddings_array.shape) == 2, f"{embeddings_array.shape}"
        return embeddings_array


    def embed_query(self, query):
        """
        Encodes a question into embeddings.
        """
        if not isinstance(query, str):
            raise ValueError("Input question must be a str")
        ret = self.client.embed(model=self.model, input=query)["embeddings"]
        assert len(ret) == 1
        ret = ret[0]
        assert len(np.array(ret).shape) == 1, f"Embedding ({ret}) is not 1D"
        return ret
