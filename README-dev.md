# Fonctionnement du repository

Lorsqu'une version est fonctionnelle et prête pour démonstration, on lui associe un tag (ex : prototype2). Le tag se crée sur la branche principale :
```
git tag -a NomDuTag -m "Mon message pour décrire brièvement cette version." numero_de_commit
```
Puis :
```
git push origin NomDuTag
```

**Attention** : avant de faire un tag, s'assurer de plsuieurs choses :
- le dépôt principal permet de faire un git clone et d'utiliser la version courante,
- le README dépôt principal est à jour pour expliquer l'utilisation et l'intérêt de la version courante,
- le dépôt ne contient pas de fichiers superflus
- tous les fichiers sont propres et clairs (pas de lignes commentées -une ligne inutile doit être supprimée-, pas d'imports inutiles...)
- le fichier ```requirements.txt``` est à jour : ```pip freeze > requirements.txt```

# Fonctionnalités et utilisation

**Voir le README principal.**

# Correstions

- Le mode update file ne fonctionne pas, le loader ne prend en charge que des folders.

# Exemples de questions

## Qui fonctionnent avec chatent-samples/samples :

- Quelles sont les universités partenaires ?
- Quand peut-on rentrer dans l'école ?
- Quels sont les horaires d'ouverture de la bibliothèque ?

## Qui ne fonctionnent pas :

- La bibliothèque est-elle ouverte le samedi ?
