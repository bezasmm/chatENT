from src.create import create_vectorstore
from src.update import update_vectorstore_file, update_vectorstore_folder
from src.question import question
from src.args import make_config, make_all_args
from src.config import create_config
from pathlib import Path

if (Path(__file__).parent / "chatent.config").exists():
    def main():
        """
        Launch ChatENT using the chatent.config file.
        """
        args = make_all_args() 
        if args.mode == "config":
            print("A configuration file already exists.")
        else:
            configuration = make_config()
            if configuration["ollama_host_url"] == "" and args.server == "ollama":
                 print("No Ollama host URL is given. Please set it in the .config file.")
                 return 0
            if configuration["openai_key"] == "" and args.server == "openai":
                 print("No OpenAI Key is given. Please set it in the configuration file.")
                 return 0
            if args.mode == "create":
                    create_vectorstore(args.folderpath, configuration['vectorstore_path'], args.chunk_size, args.chunk_overlap, args.llmmodel,
                                    args.embeddingmodel, args.server, configuration["ollama_host_url"], configuration["openai_key"], args.verbose)
            if args.mode == "update":
                    if args.update_type == "file":
                        update_vectorstore_file(args.filepath, configuration['vectorstore_path'], args.chunk_size, args.chunk_overlap, args.llmmodel,
                                                args.embeddingmodel, args.server, configuration["ollama_host_url"], configuration["openai_key"], args.verbose)
                    if args.update_type == "folder":
                        update_vectorstore_folder(args.folderpath, configuration['vectorstore_path'], args.chunk_size, args.chunk_overlap, args.llmmodel, 
                                                args.embeddingmodel, args.server, configuration["ollama_host_url"], configuration["openai_key"], args.verbose)

            if args.mode == "question":
                    question(args.question, configuration['vectorstore_path'], args.embeddingmodel, args.llmmodel, args.temperature,
                            args.server, configuration["ollama_host_url"], configuration["openai_key"], args.format, args.documents, args.verbose)
else :
    args = make_all_args()
    def main():
        """
        Launch ChatENT if chatent.config does not exist.
        """
        if args.mode == "config":
            create_config(args.path)
        if args.mode == "create":
                if args.ollama_host_url == "" and args.server == "ollama":
                    print("No Ollama host URL is given. Please set it with --ollama_host_url or create a configuration file using the config mode.")
                    return 0
                if args.openai_key == "" and args.server =="openai":
                    print("No OpenAI Key is given. Please set it with --openai_key or create a configuration file using the config mode.")
                    return 0
                create_vectorstore(args.folderpath, args.vectorstorepath, args.chunk_size, args.chunk_overlap, args.llmmodel,
                                args.embeddingmodel, args.server, args.ollama_host_url, args.openai_key, args.verbose)
        if args.mode == "update":
                if args.ollama_host_url == "" and args.server == "ollama":
                    print("No Ollama host URL is given. Please set it with --ollama_host_url or create a configuration file using the config mode.")
                    return 0
                if args.openai_key == "" and args.server == "openai":
                    print("No OpenAI Key is given. Please set it with --openai_key or create a configuration file using the config mode.")
                    return 0
                if args.update_type == "file":
                    update_vectorstore_file(args.filepath, args.vectorstorepath, args.chunk_size, args.chunk_overlap, args.llmmodel,
                                            args.embeddingmodel, args.server, args.ollama_host_url, args.openai_key, args.verbose)
                if args.update_type == "folder":
                    update_vectorstore_folder(args.folderpath, args.vectorstorepath, args.chunk_size, args.chunk_overlap, args.llmmodel, 
                                            args.embeddingmodel, args.server, args.ollama_host_url, args.openai_key, args.verbose)

        if args.mode == "question":
                if args.ollama_host_url == "" and args.server == "ollama":
                    print("No Ollama host URL is given. Please set it with --ollama_host_url or create a configuration file using the config mode.")
                    return 0
                if args.openai_key == "" and args.server == "openai":
                    print("No OpenAI Key is given. Please set it with --openai_key or create a configuration file using the config mode.")
                    return 0
                question(args.question, args.vectorstorepath, args.embeddingmodel, args.llmmodel, args.temperature,
                        args.server, args.ollama_host_url, args.openai_key, args.format, args.documents, args.verbose)

main()