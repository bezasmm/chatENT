# Ajout d'un ou de plusieurs documents au VectorStore préalablement créé

from . import loader1
from . import splitter 
from . import metadata as md
from . import args
from langchain_openai import OpenAIEmbeddings
from ollama import Client
from time import perf_counter
from codecarbon import track_emissions


def update_vectorstore_file(filepath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel : str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str, verbose : bool):
    if verbose :
        update_vectorstore_file_true(filepath, vectorstorepath, chunk_size, chunk_overlap, llmmodel, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    else :
        update_vectorstore_file_false(filepath, vectorstorepath, chunk_size, chunk_overlap, llmmodel, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)

def update_vectorstore_folder(folderpath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel : str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str, verbose : bool):
    if verbose :
        update_vectorstore_folder_true(folderpath, vectorstorepath, chunk_size, chunk_overlap, llmmodel, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    else :
        update_vectorstore_folder_false(folderpath, vectorstorepath, chunk_size, chunk_overlap, llmmodel, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)



@track_emissions
def update_vectorstore_file_true(filepath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel : str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Update the existing VectorStore with a single file, verbose version.
    """
    ustart = perf_counter()
    start = perf_counter()
    current_VS = md.getVectorStore(vectorstorepath, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    end = perf_counter()
    print("[info EXECUTION_TIME]   getVectorStore : ", end-start)
    start = perf_counter()
    fichier = loader1.load_documents_from_folder(filepath)
    end = perf_counter()
    print("[info EXECUTION_TIME]   load_pdf_auto : ", end-start)
    start = perf_counter()
    fichier_splits = splitter.splitter(fichier, chunk_size, chunk_overlap)
    end = perf_counter()
    print("[info EXECUTION_TIME]   splitter : ", end-start)
    start = perf_counter()
    if embeddingmodelserver == "openai":
        embedding_function = OpenAIEmbeddings(model=embeddingmodel)
    if embeddingmodelserver == "ollama":
        embedding_function = md.OllamaEmbeddings(model=embeddingmodel, client=Client(host=ollamaClient))
    splits_meta = md.modify_metadata_auto(fichier_splits, embedding_function, llmmodel, embeddingmodel, ollamaClient, openai_key)
    end = perf_counter()
    print("[info EXECUTION_TIME]   modify_metadata_auto : ", end-start)
    start = perf_counter()
    current_VS.add_documents(splits_meta)
    end = perf_counter()
    print("[info EXECUTION_TIME]   add_documents : ", end-start)
    start = perf_counter()
    current_VS.save_local(folder_path = vectorstorepath)
    end = perf_counter()
    print("[info EXECUTION_TIME]   save_local : ", end-start)
    start = perf_counter()
    print("[info EXECUTION_TIME]   TOTAL : ", end-ustart)
    print("\n-- VectorStore updated with 1 document from", filepath,"--\n")

@track_emissions
def update_vectorstore_folder_true(folderpath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel : str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Update the existing VectorStore with a folder, verbose version.
    """
    ustart = perf_counter()
    start = perf_counter()
    current_VS = md.getVectorStore(vectorstorepath, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    end = perf_counter()
    print("[info EXECUTION_TIME]   getVectorStore : ", end-start)
    start = perf_counter()
    dossier = loader1.load_documents_from_folder(folderpath)
    end = perf_counter()
    print("[info EXECUTION_TIME]   load_pdf_auto : ", end-start)
    start = perf_counter()
    dossier_splits = splitter.splitter(dossier, chunk_size, chunk_overlap)
    end = perf_counter()
    print("[info EXECUTION_TIME]   splitter : ", end-start)
    start = perf_counter()
    if embeddingmodelserver == "openai":
        embedding_function = OpenAIEmbeddings(model=embeddingmodel)
    if embeddingmodelserver == "ollama":
        embedding_function = md.OllamaEmbeddings(model=embeddingmodel, client=Client(host=ollamaClient))
    splits_meta = md.modify_metadata_auto(dossier_splits, embedding_function, llmmodel, embeddingmodel, ollamaClient, openai_key)
    end = perf_counter()
    print("[info EXECUTION_TIME]   modify_metadata_auto : ", end-start)
    start = perf_counter()
    current_VS.add_documents(splits_meta)
    end = perf_counter()
    print("[info EXECUTION_TIME]   add_documents : ", end-start)
    start = perf_counter()
    current_VS.save_local(folder_path = vectorstorepath)
    end = perf_counter()
    print("[info EXECUTION_TIME]   save_local : ", end-start)
    start = perf_counter()
    print("[info EXECUTION_TIME]   TOTAL : ", end-ustart)
    num_docs = 0
    meta = []
    for doc in dossier:
        if doc.metadata['source'] not in meta :
            num_docs+=1
            meta.append(doc.metadata['source'])
    print("\n-- VectorStore updated with ", num_docs, " documents from ", folderpath,"--\n")



def update_vectorstore_file_false(filepath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel : str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Update the existing VectorStore with a single file.
    """
    current_VS = md.getVectorStore(vectorstorepath, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    fichier = loader1.load_documents_from_folder(filepath)
    fichier_splits = splitter.splitter(fichier, chunk_size, chunk_overlap)
    if embeddingmodelserver == "openai":
        embedding_function = OpenAIEmbeddings(model=embeddingmodel)
    if embeddingmodelserver == "ollama":
        embedding_function = md.OllamaEmbeddings(model=embeddingmodel, client=Client(host=ollamaClient))
    splits_meta = md.modify_metadata_auto(fichier_splits, embedding_function, llmmodel, embeddingmodel, ollamaClient, openai_key)
    current_VS.add_documents(splits_meta)
    current_VS.save_local(folder_path = vectorstorepath)
    print("\nVectorStore updated with 1 document from", filepath,".\n")


def update_vectorstore_folder_false(folderpath : str, vectorstorepath : str, chunk_size : int, chunk_overlap : int, llmmodel : str, embeddingmodel : str, embeddingmodelserver : str, ollamaClient : str, openai_key : str):
    """
    Update the existing VectorStore with a folder.
    """
    current_VS = md.getVectorStore(vectorstorepath, embeddingmodel, embeddingmodelserver, ollamaClient, openai_key)
    dossier = loader1.load_documents_from_folder(folderpath)
    dossier_splits = splitter.splitter(dossier, chunk_size, chunk_overlap)
    if embeddingmodelserver == "openai":
        embedding_function = OpenAIEmbeddings(model=embeddingmodel)
    if embeddingmodelserver == "ollama":
        embedding_function = md.OllamaEmbeddings(model=embeddingmodel, client=Client(host=ollamaClient))
    splits_meta = md.modify_metadata_auto(dossier_splits, embedding_function, llmmodel, embeddingmodel, ollamaClient, openai_key)
    current_VS.add_documents(splits_meta)
    current_VS.save_local(folder_path = vectorstorepath)
    num_docs = 0
    meta = []
    for doc in dossier:
        if doc.metadata['source'] not in meta :
            num_docs+=1
            meta.append(doc.metadata['source'])
    print("\n-- VectorStore updated with ", num_docs, " documents from ", folderpath,"--\n")