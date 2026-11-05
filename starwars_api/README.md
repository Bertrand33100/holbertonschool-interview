#!/usr/bin/node
# Personnages de Star Wars

Ce projet contient le script `0-starwars_characters.js`. Il récupère les
personnages d'un film à l'aide de l'API Star Wars, puis affiche leurs noms dans
l'ordre fourni par la liste `characters` du film.

## Utilisation

Le script nécessite Node.js et le module `request` :

```sh
npm install request
./0-starwars_characters.js 3
```

L'argument est l'identifiant du film. Par exemple, `3` affiche les personnages
de *Return of the Jedi*, un nom par ligne.
