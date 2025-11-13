# Initialisation du fichier de configuration

def create_config(path):
    """
    Creates the configuration file.
    """
    nom=path
    fichier = open(nom, "w")
    fichier.write('vectorstore_path = "./chatent/vectorstore"\n# To complete\nopenai_key = ""\n# plaintext / json / csv / xml\nformat = "json"\n# ollama / openai\nserver = "ollama"\n# To complete\nollama_host_url = ""\nembeddingmodel_ollama = "nomic-embed-text"\nllmmodel_ollama = "gemma2:27b"\nembeddingmodel_openai = "text-embedding-3-large"\nllmmodel_openai = "gpt-3.5-turbo-0125"\ntemperature = 0.7\nchunk_size = 1500\nchunk_overlap = 1000')
    print("-- Configuration file created at ", nom,"--")
