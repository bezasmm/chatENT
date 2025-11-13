import argparse
from . import readconfig
from . import args_create, args_update, args_question, args_config

def make_config():
    """
    Create a configuration based on chatent.config if it exists, or default values.
    """
    configuration = readconfig.load_config()
    return configuration

def make_all_args():
    """
    Make args for all modes of use (config, create, update, question)
    """
    parser = argparse.ArgumentParser(prog="chatENT", description="Ask questions related to any document of the ENT!", epilog="ChatENT aims at simplifying ENSMA students' lives. Are you looking for an information? It might be somewhere in the ENT documents! Rather than searching desperately, just ask ChatENT, it will give you the answer and show you the relevant document(s).")
    # Choix du mode
    mode_subparser = parser.add_subparsers(dest="mode", required=True, help="Use mode: config (create a configuration file to set your own parameters), create (create a database from a set of documents), update (update the existing database with new documents) or question (question ChatENT about the documents in the database).")
    create_parser = mode_subparser.add_parser("create", description="Create a VectorStore from a folder containing the documents. If there is a configuration file, optional arguments overwrite it.")
    update_parser = mode_subparser.add_parser("update", description="Update the existing VectorStore with new documents from a folder, or a single document.")
    question_parser = mode_subparser.add_parser("question", description="Question ChatENT about the documents stored in the VectorStore. If there is a configuration file, optional arguments overwrite it.")
    config_parser = mode_subparser.add_parser("config", description="Create a configuration file to set your own parameters.")
    # arguments nécessaires
    create_parser.add_argument("folderpath", type=str, help="Path to the folder used to create the VectorStore.")
    update_type_parser = update_parser.add_subparsers(dest="update_type", required=True, help="Update the existing VectorStore: single file or folder.")
    update_file = update_type_parser.add_parser("file", description="Update the existing VectorStore with a single file. If there is a configuration file, optional arguments overwrite it.")
    update_file.add_argument("filepath", type=str, help="Path to the file that should be added to the VectorStore.")
    update_folder = update_type_parser.add_parser("folder", description="Update the existing VectorStore with a folder. If there is a configuration file, optional arguments overwrite it.")
    update_folder.add_argument("folderpath", type=str, help="Path to the folder that should be added to the VectorStore.")
    question_parser.add_argument("question", type=str, help="Question asked to ChatENT.")
    args_config.make_args_config(config_parser)
    args_create.make_args_create(create_parser)
    args_update.make_args_update(update_file, update_folder)
    args_question.make_args_question(question_parser)

    return parser.parse_args()
