# Prototype4

OBS: This is a group university project (members listed in Presentation_BE.pdf). "carpigiv" is my (Victor Bezas) university and GitLab username.


## Setup

Start by cloning this repository:
```
git clone https://gitlab-ia.ensma.fr/be2024/chatent/chatent.git
```


Then create a virtual environment and install the requirements:
```
pip install -r requirements.txt
```

Install these utils:
```
sudo apt-get update
sudo apt-get install -y tesseract-ocr poppler-utils
```

## Use

This version is used exclusively with command lines.

### Create a configuration file

In order to use ChatENT, it is simpler to create a configuration file. If you want to use the default parameters and not create a configuration file, you will have to give an Ollama host URL or an OpenAI Key in the arguments.

Command:
```
python3 main.py config
```

Optional arguments:


- ```--path``` (string): Path to the configuration file.

### Create a VectorStore

Command:
```
python3 main.py create path/to/folder
```

Optional arguments:


- ```--chunk_size``` (integer): Chunks size to split the text.
- ```--chunk_overlap``` (integer): Chunks overlapping size to split the text.
- ```--llmmodel``` (string): LLM used.
- ```--embeddingmodel``` (string): Model used to embed the documents.
- ```--vectorstorepath``` (string): Path to the VectorStore.
- ```--server``` (string): Server used to embed the documents (ollama or openai).
- ```--ollama_host_url``` (string): URL of the Ollama client.
- ```--openai_key``` (string): OpenAI Key to use a GPT model.
- ```--verbose```: Show execution time and CodeCarbon logs.


### Update the VectorStore

The update mode takes a path to a folder or a single file to add it to the existing VectorStore.

Command to add a file:
```
python3 main.py update file path/to/document2.pdf
```


Command to add a folder:
```
python3 main.py update folder path/to/folder2
```


Optional arguments:


- ```--chunk_size``` (integer): Chunks size to split the text.
- ```--chunk_overlap``` (integer): Chunks overlapping size to split the text.
- ```--llmmodel``` (string): LLM used.
- ```--embeddingmodel``` (string): Model used to embed the documents.
- ```--vectorstorepath``` (string): Path to the VectorStore.
- ```--server``` (string): Server used to embed the documents (ollama or openai).
- ```--ollama_host_url``` (string): URL of the Ollama client.
- ```--openai_key``` (string): OpenAI Key to use a GPT model.
- ```--verbose```: Show execution time and CodeCarbon logs.

### Questionning ChatENT

Command:
```
python3 main.py question "My question?" 
```

Optional arguments:


- ```--llmmodel``` (string): LLM used
- ```--temperature``` (float): Temperature for the LLM.
- ```--ollama_host_url``` (string): URL of the Ollama client.
- ```--openai_key``` (string): OpenAI Key to use a GPT model.
- ```--embeddingmodel``` (string): Model used to embed the documents.
- ```--vectorstorepath``` (string): Path to the VectorStore.
- ```--server``` (string): Server used to embed the documents (ollama or openai).
- ```--format``` (string): Output format.
- ```--documents```: Give the relevant chunks used to answer.
- ```--verbose```: Show execution time and CodeCarbon logs.


**Warning**: use " and not ' for the question, because if it contains apostrophes the argument won't be valid.


## Configuration file

The current version can execute a complete RAG loop. The demonstration given here can support different file types (PDF, scanned documents, ZIP, Word, PowerPoint).

This prototype has a configuration file that allows to use either OpenAI (with a key), or Ollama (with a host URL) to question a model, and to change all parameters:

- ```vectorstore_path```: Desired path to the VectorStore.
- ```openai_key```: OpenAI key to use a GPT model.
- ```format```: Output format (plaintext, json, csv or xml).
- ```server```: Server used to embed the documents (ollama or openai).
- ```ollama_host_url```: URL of the Ollama client.
- ```embeddingmodel_ollama```: Model used to embed the documents when using Ollama.
- ```llmmodel_ollama```: LLM used when using Ollama.
- ```embeddingmodel_openai```: Model used to embed the documents when using OpenAI.
- ```llmmodel_openai```: LLM used when using OpenAI.
- ```temperature```: Temperature for the LLM.
- ```chunk_size```: Chunks size to split the text.
- ```chunk_overlap```: Chunks overlapping size to split the text.


If some of these arguments are passed as arguments within the command line, the values of the configuration file are overwritten by the values in the command line.
