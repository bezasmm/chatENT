from pathlib import Path
from . import args

def make_args_create(create_parser):
    """
    Make argumnents for the create mode. Using default values if no configuration file.
    """
    if (Path(__file__).parent.parent / "chatent.config").exists():
        configuration = args.make_config()
        create_parser.add_argument("--chunk_size", type=int, default=configuration['chunk_size'], help="Chunks size to split the text.")
        create_parser.add_argument("--chunk_overlap", type=int, default=configuration['chunk_overlap'], help="Chunks overlapping size to split the text.")
        if configuration["server"] == "ollama":
            llmconfig = configuration["llmmodel_ollama"]
            embeddingconfig = configuration["embeddingmodel_ollama"]
        if configuration["server"] == "openai":
            llmconfig = configuration["llmmodel_openai"]
            embeddingconfig = configuration["embeddingmodel_openai"]
        create_parser.add_argument("--llmmodel", type=str, default=llmconfig, help="LLM used.")
        create_parser.add_argument("--embeddingmodel", type=str, default=embeddingconfig, help="Model used to embed the documents.")
        create_parser.add_argument("--vectorstorepath", type=str, default=configuration['vectorstore_path'], help="Path to the VectorStore, default value: current directory.")
        create_parser.add_argument("--server", type=str, default=configuration["server"], help="Server used to embed the documents, 'openai' or 'ollama'.")
        create_parser.add_argument("--ollama_host_url", type=str, default=configuration["ollama_host_url"], help="URL of the Ollama client, to be passed as an argument or given in the configuration file.")
        create_parser.add_argument("--openai_key", type=str, default=configuration["openai_key"], help="OpenAI Key to use a GPT model, to be passed as an argument or given in the configuration file.")
        create_parser.add_argument("--verbose", help="Show execution time and CodeCarbon logs.", action="store_true")
    else:
        create_parser.add_argument("--chunk_size", type=int, default=1500, help="Chunks size to split the text, default value: 1500.")
        create_parser.add_argument("--chunk_overlap", type=int, default=1000, help="Chunks overlapping size to split the text, default value: 1000.")
        create_parser.add_argument("--llmmodel", type=str, default="gemma2:27b", help="LLM used, default value: gemma2:27b.")
        create_parser.add_argument("--embeddingmodel", type=str, default="nomic-embed-text", help="Model used to embed the documents, default value: nomic-embed-text.")
        create_parser.add_argument("--vectorstorepath", type=str, default="vectorstore", help="Path to the VectorStore, default value: current directory.")
        create_parser.add_argument("--server", type=str, default="ollama", help="Server used to embed the documents, default value: ollama.")
        create_parser.add_argument("--ollama_host_url", type=str, default="", help="URL of the Ollama client, to be passed as an argument or given in the configuration file.")
        create_parser.add_argument("--openai_key", type=str, default="", help="OpenAI Key to use a GPT model, to be passed as an argument or given in the configuration file.")
        create_parser.add_argument("--verbose", help="Show execution time and CodeCarbon logs.", action="store_true")