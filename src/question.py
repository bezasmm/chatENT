# Interrogation du modèle à partir du VectorStore existant

from . import retriever 
from . import metadata
from . import args
from . import answer_data
from time import perf_counter
from codecarbon import track_emissions


def question(question : str, vectorstorepath : str, embedding_model : str, llmmodel : str, temperature : float, embeddingmodelserver :str, ollamaClient : str, openai_key : str, format : str, documents : bool, verbose : bool):
    if verbose :
        question_true(question, vectorstorepath, embedding_model, llmmodel, temperature, embeddingmodelserver, ollamaClient, openai_key, format, documents)
    else :
        question_false(question, vectorstorepath, embedding_model, llmmodel, temperature, embeddingmodelserver, ollamaClient, openai_key, format, documents)

@track_emissions
def question_true(question : str, vectorstorepath : str, embedding_model : str, llmmodel : str, temperature : float, embeddingmodelserver :str, ollamaClient : str, openai_key : str, format : str, documents : bool):
    """
    Questions the model, verbose version.
    """
    qstart = perf_counter()
    start = perf_counter()
    vectorStore = metadata.getVectorStore(vectorstorepath, embedding_model, embeddingmodelserver, ollamaClient, openai_key)
    end = perf_counter()
    print("[info EXECUTION_TIME]   getVectorStore : ", end-start)
    start = perf_counter()
    result = retriever.rag_chain(vectorStore, llmmodel, temperature, question, embeddingmodelserver, ollamaClient, openai_key)
    if embeddingmodelserver == "ollama":
        answer = result['answer']
    if embeddingmodelserver == "openai":
        answer = result['answer'].content
    relateddocs = result['documents_used']
    end = perf_counter()
    print("[info EXECUTION_TIME]   rag_chain : ", end-start)
    if format == "plaintext":
        if documents:
            print("\n Answer : \n ", answer, "\n Related documents : ")
            i = 0
            for item in relateddocs:
                i+=1
                print("\n Split [", i, "] :", item.metadata, "\n")
            end = perf_counter()
            print("[info EXECUTION_TIME]   TOTAL : ", end-qstart)
        else:
            print("\n", answer, "\n")
            end = perf_counter()
            print("[info EXECUTION_TIME]   TOTAL : ", end-qstart)
    else:
        answer_df = answer_data.answer_data(question, answer, relateddocs, format, documents)
        end = perf_counter()
        print("[info EXECUTION_TIME]   TOTAL : ", end-qstart)
        print(answer_df.df)


def question_false(question : str, vectorstorepath : str, embedding_model : str, llmmodel : str, temperature : float, embeddingmodelserver : str, ollamaClient : str, openai_key : str, format : str, documents : bool):
    """
    Questions the model.
    """
    vectorStore = metadata.getVectorStore(vectorstorepath, embedding_model, embeddingmodelserver, ollamaClient, openai_key)
    result = retriever.rag_chain(vectorStore, llmmodel, temperature, question, embeddingmodelserver, ollamaClient, openai_key)
    if embeddingmodelserver == "ollama":
        answer = result['answer']
    if embeddingmodelserver == "openai":
        answer = result['answer'].content
    relateddocs = result['documents_used']
    context_list = []
    metadata_list = []
    if format == "plaintext":
        if documents:
            print("\n Answer : \n ", answer, "\n Related documents :")
            i = 0
            for item in relateddocs:
                context_list.append(item.page_content)
                metadata_list.append(item.metadata)
                i+=1

            for x in range(0, i):
                print("\n Split [", x+1, "] :\n")
                print("Context: \n", context_list[x], "\n")
                print("Metadata: ", metadata_list[x], "\n")
        else:
            print("\n ", answer, "\n")
    else:
        answer_df = answer_data.answer_data(question, answer, relateddocs, format, documents)
        print(answer_df.df)
