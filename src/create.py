# Création du VectorStore avec les documents courants

from . import loader1
from . import splitter 
from . import metadata 
from . import args
from time import perf_counter
from codecarbon import track_emissions

# Fonctionne avec OpenAI ou Ollama, mais pour Ollama les métadonnées Titre et Keywords ne sont pas ajoutées.

def create_vectorstore(folderpath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel :str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str, verbose : bool):
    if verbose :
        create_vectorstore_true(folderpath, vectorstorepath, chunk_size, chunk_overlap, llmmodel, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    else :
        create_vectorstore_false(folderpath, vectorstorepath, chunk_size, chunk_overlap, llmmodel, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)

@track_emissions
def create_vectorstore_true(folderpath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel :str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Create a VectorStore based on a folder, verbose version.
    """
    cstart = perf_counter()
    start = perf_counter()
    docs = loader1.load_documents_from_folder(folderpath)
    end = perf_counter()
    print("[info EXECUTION_TIME]   load_pdf_auto : ", end-start)
    start = perf_counter()
    split_doc = splitter.splitter(docs, chunk_size, chunk_overlap)
    end = perf_counter()
    print("[info EXECUTION_TIME]   splitter : ", end-start)
    start = perf_counter()
    metadata.vectorstore_for_retriever( vectorstorepath, split_doc, llmmodel, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    end = perf_counter()
    print("[info EXECUTION_TIME]   vectorstore_for_retriever : ", end-start)
    print("[info EXECUTION_TIME]   TOTAL : ", end-cstart)
    num_docs = 0
    meta = []
    for doc in docs:
        if doc.metadata['source'] not in meta :
            num_docs+=1
            meta.append(doc.metadata['source'])
    print("\n-- VectorStore created with", num_docs,"documents from", folderpath,"and stored in", vectorstorepath, "--\n")

def create_vectorstore_false(folderpath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel : str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Create a VectorStore based on a folder.
    """
    docs = loader1.load_documents_from_folder(folderpath)
    split_doc = splitter.splitter(docs, chunk_size, chunk_overlap)
    metadata.vectorstore_for_retriever( vectorstorepath, split_doc, llmmodel, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    num_docs = 0
    meta = []
    for doc in docs:
        if doc.metadata['source'] not in meta :
            num_docs+=1
            meta.append(doc.metadata['source'])
    print("\n-- VectorStore created with", num_docs ,"documents from", folderpath,"and stored in", vectorstorepath, "--\n")

