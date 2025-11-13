## Utilisation

Cette version s'utilise exclusivement depuis la console, et la commande associée peut prendre différents paramètres et options.

### Mode verbose

Pour n'importe quel mode, il est possible de rajouter ```--verbose``` en paramètre pour faire afficher les temps dexécution de chaque fonction appelée.

### Création d'un vectorstore

Commande :
```
python3 main.py create --folderpath="path/folder"
```
Arguments optionnels :
```
python3 main.py create --folderpath="path/folder" --chunk_size=1500 --chunk_overlap=1000 --embeddingmodel="text-embedding-3-large" --verbose
```
La taille des chunks et celle de leur chevauchement ainsi que le modèle d'embedding sont des paramètres optionnels dont les valeurs par défaut sont celles renseignées dans le fichier ```configchatent.txt``` ou, s'il n'existe pas, dans le fichier ```config.py```.

### Mise à jour du vectorstore

Deux modes sont disponibles pour la mise à jour, ```file``` ou ```folder```, permettant d'ajouter soit un fichier soit un dossier de fichiers.

Commande en mode file :
```
python3 main.py update file --filepath="path/document.pdf"
```
Arguments optionnels :
```
python3 main.py update file --filepath="path/document.pdf" --chunk_size=1500 --chunk_overlap=1000 --embeddingmodel="text-embedding-3-large" --verbose
```

Commande en mode folder :
```
python3 main.py update folder --folderpath="path/folder2"
```
Arguments optionnels :
```
python3 main.py update folder --folderpath="path/folder2" --chunk_size=1500 --chunk_overlap=1000 --embeddingmodel="text-embedding-3-large" --verbose
```

La taille des chunks et celle de leur chevauchement ainsi que le modèle d'embedding sont des paramètres optionnels dont les valeurs par défaut sont celles renseignées dans le fichier ```configchatent.txt``` ou, s'il n'existe pas, dans le fichier ```config.py```.

### Questionnement du modèle

Commande :
```
python3 main.py question --question="Ma question ?"
```
Arguments optionnels :
```
python3 main.py question --question="Ma question ?" --embeddingmodel="text-embedding-3-large" --llmmodel="gpt-3.5-turbo-0125" --verbose
```
Le modèle d'embedding et le LLM utilisé sont des paramètres optionnels dont les valeurs par défaut sont celles renseignées dans le fichier ```configchatent.txt``` ou, s'il n'existe pas, dans le fichier ```config.py```.
**Attention** à bien utiliser " et pas ' pour délimiter la question, car si celle-ci comporte des apostrophes l'argument ne sera plus valide.
