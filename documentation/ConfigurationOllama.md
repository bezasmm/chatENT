# Installation Ollama et Docker

*Utilisation du répertoire Github <https://github.com/valiantlynx/ollama-docker>*


***Création de nos fichiers***


Création de deux répertoires différents : 
```
mkdir ollama-docker-Embedding
```
```
mkdir ollama-docker-LLM
```
***Utilisation***
Nous allons créer deux répertoires avec deux fichiers différents; l'objectif est de pouvoir gérer, sur le CPU, le modèle d'Embedding, et sur le GPU, le Large Language Model. Cela permet d'éviter deux chargements du GPU, un pour l'Embedding et le second pour le RAG (et donc de gagner du temps de chargement).
1. Embedding
```
cd ollama-docker-Embedding
```
```
git clone https://github.com/valiantlynx/ollama-docker.git
```
```
rm -r docker-compose-ollama-gpu.yaml docker-compose.yml
```
**Nous allons maintenant créer un nouveau fichier `docker-compose.yml`**
```
nano docker-compose.yml
```
```
version: '3.8'
services:
 app:
   build: .
   ports:
     - 8000:8000
     - 5678:5678
   volumes:
     - .:/code
   command: uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
   restart: always
   depends_on:
     - ollama
   networks:
     - ollama-embedding-cpu-docker

 ollama:
   image: ollama/ollama:latest
   ports:
     - 7870:11434
   volumes:
     - .:/code
     - ./ollama/ollama-embedding-cpu:/root/.ollama
   container_name: ollama-embedding
   pull_policy: always
   tty: true
   restart: always
   environment:
     - OLLAMA_KEEP_ALIVE=24h
     - OLLAMA_HOST=0.0.0.0
     - CUDA_VISIBLE_DEVICES=""
   networks:
     - ollama-embedding-cpu-docker

networks:
 ollama-embedding-cpu-docker:
   external: false
```
**Exécution**
````
docker-compose up -d
````


2. Large Language Model
```
cd ollama-docker-LLM
```
```
git clone https://github.com/valiantlynx/ollama-docker.git
```
```
rm -r docker-compose-ollama-gpu.yaml docker-compose.yml
```
**Nous allons maintenant créer un nouveau fichier `docker-compose-ollama-gpu.yaml`**
```
nano docker-compose.yml
```
```
version: '3.8'

services:
 app:
   build: .
   ports:
     - 8000:8000
     - 5678:5678
   volumes:
     - .:/code
   command: uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
   restart: always
   depends_on:
     - ollama
     - ollama-webui
   networks:
     - ollama-llm-gpu-docker

 ollama:
   volumes:
     - ./ollama/ollama-llm-gpu:/root/.ollama
   container_name: ollama-llm
   pull_policy: always
   tty: true
   restart: unless-stopped
   image: ollama/ollama:latest
   ports:
     - 7869:11434
   environment:
     - OLLAMA_KEEP_ALIVE=24h
   networks:
     - ollama-llm-gpu-docker
   deploy:
     resources:
       reservations:
         devices:
           - driver: nvidia
             count: 1
             capabilities: [gpu]

 ollama-webui:
   image: ghcr.io/open-webui/open-webui:main
   container_name: ollama-webui
   volumes:
     - ./ollama/ollama-webui:/app/backend/data
   depends_on:
     - ollama
   ports:
     - 8080:8080
   environment: # https://docs.openwebui.com/getting-started/env-configuration#default_models
     - OLLAMA_BASE_URLS=http://host.docker.internal:7869 #comma separated ollama hosts
     - ENV=dev
     - WEBUI_AUTH=False
     - WEBUI_NAME=valiantlynx AI
     - WEBUI_URL=http://localhost:8080
     - WEBUI_SECRET_KEY=t0p-s3cr3t
   extra_hosts:
     - host.docker.internal:host-gateway
   restart: unless-stopped
   networks:
     - ollama-llm-gpu-docker

networks:
 ollama-llm-gpu-docker:
   external: false
```
**Exécution**
````
docker-compose -f docker-compose-ollama-gpu.yaml up -d
````

# Configuration Ollama 
Maintenant que nous avons téléchargé Ollama sur le serveur, il est possible de télécharger les modèles de LLM ainsi que d'embedding que nous allons utiliser.
````
docker exec -it ollama /bin/bash
````
***Cette manipulation nou permet d'entrer dans le docker ollama afin d'installer tous les éléments que nous voulons***
1. Installation d'un modèle 
````
ollama pull <nomModele>
````
2. Supression d'un modèle 
````
ollama delete <nomModele>
````
> **Remarque**
> Il est possible que cette commande ne marche pas. Dans ce cas là:
```
cd root/.ollama/model
```
```
cd manifest
```
Ce dossier nous permet de connaître les fichiers ```sha256 ...```correspondant à notre modèle : les noter puis supprimer ce fichier.
````
cd blobs
````
Supprimer les fichiers notés auparavant. 
## Les modèles utilisés
- LLM : ```gemma2:27b``` - modèle de 16GB
- Embedding : ```all-MiniLM-L6-v2```

Vous pouvez maintenant 
- Accéder à WebUI via <http://localhost:8000/>
- Utiliser un programme RAG en utilisant les modèles téléchargés sur le serveur