from argparse import BooleanOptionalAction
from pathlib import Path
from . import args

def make_args_question(question_parser):
    """
    Make argumnents for the question mode. Using default values if no configuration file.
    """
    if (Path(__file__).parent.parent / "chatent.config").exists():
        configuration = args.make_config()
        if configuration["server"] == "ollama":
            llmconfig = configuration["llmmodel_ollama"]
            embeddingconfig = configuration["embeddingmodel_ollama"]
        if configuration["server"] == "openai":
            llmconfig = configuration["llmmodel_openai"]
            embeddingconfig = configuration["embeddingmodel_openai"]
        question_parser.add_argument("--llmmodel", type=str, default=llmconfig, help="LLM used.")
        question_parser.add_argument("--temperature", type=float, default=configuration['temperature'], help="Temperature for the LLM.")
        question_parser.add_argument("--ollama_host_url", type=str, default=configuration["ollama_host_url"], help="URL of the Ollama client, to be passed as an argument or given in the configuration file.")
        question_parser.add_argument("--openai_key", type=str, default=configuration["openai_key"], help="OpenAI Key to use a GPT model, to be passed as an argument or given in the configuration file.")
        question_parser.add_argument("--embeddingmodel", type=str, default=embeddingconfig, help="Model used to embed the documents.")
        question_parser.add_argument("--vectorstorepath", type=str, default=configuration['vectorstore_path'], help="Path to the VectorStore, default value: current directory.")
        question_parser.add_argument("--server", type=str, default=configuration['server'], help="Server used to embed the documents, 'openai' or 'ollama'.")
        question_parser.add_argument("--format", type=str, default=configuration['format'], help="Output format: plaintext, json, csv or xml.")
        question_parser.add_argument("--documents", action=BooleanOptionalAction, help="Give the relevant chunks used to answer.")
        question_parser.add_argument("--verbose", help="Show execution time and CodeCarbon logs.", action="store_true")
    else:
        question_parser.add_argument("--llmmodel", type=str, default="gemma2:27b", help="LLM used, default value: gemma2:27b.")
        question_parser.add_argument("--temperature", type=float, default=0.7, help="Temperature for the LLM, default value: 0.7.")
        question_parser.add_argument("--ollama_host_url", type=str, default="", help="URL of the Ollama client, to be passed as an argument or given in the configuration file.")
        question_parser.add_argument("--openai_key", type=str, default="", help="OpenAI Key to use a GPT model, to be passed as an argument or given in the configuration file.")
        question_parser.add_argument("--embeddingmodel", type=str, default="nomic-embed-text", help="Model used to embed the documents, default value: nomic-embed-text.")
        question_parser.add_argument("--vectorstorepath", type=str, default="vectorstore", help="Path to the VectorStore, default value: current directory.")
        question_parser.add_argument("--server", type=str, default="ollama", help="Server used to embed the documents, default value: ollama.")
        question_parser.add_argument("--format", type=str, default="plaintext", help="Output format, default value: plaintext.")
        question_parser.add_argument("--documents", action=BooleanOptionalAction, help="Give the relevant chunks used to answer.")
        question_parser.add_argument("--verbose", help="Show execution time and CodeCarbon logs.", action="store_true")
    