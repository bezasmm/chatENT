from pathlib import Path
from . import args

def make_args_update(update_file, update_folder):
    """
    Make argumnents for the update mode. Using default values if no configuration file.
    """
    if (Path(__file__).parent.parent / "chatent.config").exists():
        configuration = args.make_config()
        if configuration["server"] == "ollama":
            llmconfig = configuration["llmmodel_ollama"]
            embeddingconfig = configuration["embeddingmodel_ollama"]
        if configuration["server"] == "openai":
            llmconfig = configuration["llmmodel_openai"]
            embeddingconfig = configuration["embeddingmodel_openai"]

        update_file.add_argument("--chunk_size", type=int, default=configuration['chunk_size'], help="Chunks size to split the text.")
        update_file.add_argument("--chunk_overlap", type=int, default=configuration['chunk_overlap'], help="Chunks overlapping size to split the text.")
        update_file.add_argument("--llmmodel", type=str, default=llmconfig, help="LLM used.")
        update_file.add_argument("--embeddingmodel", type=str, default=embeddingconfig, help="Model used to embed the documents.")
        update_file.add_argument("--vectorstorepath", type=str, default=configuration['vectorstore_path'], help="Path to the VectorStore, default value: current directory.")
        update_file.add_argument("--server", type=str, default=configuration['server'], help="Server used to embed the documents, 'openai' or 'ollama'.")
        update_file.add_argument("--ollama_host_url", type=str, default=configuration["ollama_host_url"], help="URL of the Ollama client, to be passed as an argument or given in the configuration file.")
        update_file.add_argument("--openai_key", type=str, default=configuration["openai_key"], help="OpenAI Key to use a GPT model, to be passed as an argument or given in the configuration file.")
        update_file.add_argument("--verbose", help="Show execution time and CodeCarbon logs.", action="store_true")

        update_folder.add_argument("--chunk_size", type=int, default=configuration['chunk_size'], help="Chunks size to split the text.")
        update_folder.add_argument("--chunk_overlap", type=int, default=configuration['chunk_overlap'], help="Chunks overlapping size to split the text.")
        update_folder.add_argument("--llmmodel", type=str, default=llmconfig, help="LLM used.")
        update_folder.add_argument("--embeddingmodel", type=str, default=embeddingconfig, help="Model used to embed the documents.")
        update_folder.add_argument("--vectorstorepath", type=str, default=configuration['vectorstore_path'], help="Path to the VectorStore, default value: current directory.")
        update_folder.add_argument("--server", type=str, default=configuration["server"], help="Server used to embed the documents, 'openai' or 'ollama'.")
        update_folder.add_argument("--ollama_host_url", type=str, default=configuration["ollama_host_url"], help="URL of the Ollama client, to be passed as an argument or given in the configuration file.")
        update_folder.add_argument("--openai_key", type=str, default=configuration["openai_key"], help="OpenAI Key to use a GPT model, to be passed as an argument or given in the configuration file.")
        update_folder.add_argument("--verbose", help="Show execution time and CodeCarbon logs.", action="store_true")
        
    else:
        update_file.add_argument("--chunk_size", type=int, default=1500, help="Chunks size to split the text, default value: 1500.")
        update_file.add_argument("--chunk_overlap", type=int, default=1000, help="Chunks overlapping size to split the text, default value: 1000.")
        update_file.add_argument("--llmmodel", type=str, default="gemma2:27b", help="LLM used, default value: gemma2:27b.")
        update_file.add_argument("--embeddingmodel", type=str, default="nomic-embed-text", help="Model used to embed the documents, default value: nomic-embed-text.")
        update_file.add_argument("--vectorstorepath", type=str, default="vectorstore", help="Path to the VectorStore, default value: current directory.")
        update_file.add_argument("--server", type=str, default="ollama", help="Server used to embed the documents, default value: ollama.")
        update_file.add_argument("--ollama_host_url", type=str, default="", help="URL of the Ollama client, to be passed as an argument or given in the configuration file.")
        update_file.add_argument("--openai_key", type=str, default="", help="OpenAI Key to use a GPT model, to be passed as an argument or given in the configuration file.")
        update_file.add_argument("--verbose", help="Show execution time and CodeCarbon logs.", action="store_true")
        
        update_folder.add_argument("--chunk_size", type=int, default=1500, help="Chunks size to split the text, default value: 1500.")
        update_folder.add_argument("--chunk_overlap", type=int, default=1000, help="Chunks overlapping size to split the text, default value: 1000.")
        update_folder.add_argument("--llmmodel", type=str, default="gemma2:27b", help="LLM used, default value: gemma2:27b.")
        update_folder.add_argument("--embeddingmodel", type=str, default="nomic-embed-text", help="Model used to embed the documents, default value: nomic-embed-text.")
        update_folder.add_argument("--vectorstorepath", type=str, default="vectorstore", help="Path to the VectorStore, default value: current directory.")
        update_folder.add_argument("--server", type=str, default="ollama", help="Server used to embed the documents, default value: ollama.")
        update_folder.add_argument("--ollama_host_url", type=str, default="", help="URL of the Ollama client, to be passed as an argument or given in the configuration file.")
        update_folder.add_argument("--openai_key", type=str, default="", help="OpenAI Key to use a GPT model, to be passed as an argument or given in the configuration file.")
        update_folder.add_argument("--verbose", help="Show execution time and CodeCarbon logs.", action="store_true")
        
