#!/usr/bin/node
const request = require('request');

const movieId = process.argv[2];
const filmUrl = `https://swapi-api.hbtn.io/api/films/${movieId}`;

request(filmUrl, (error, response, body) => {
  if (error) {
    console.error(error.message);
    return;
  }

  if (!response || response.statusCode !== 200) {
    console.error('Impossible de récupérer le film.');
    return;
  }

  let film;
  try {
    film = JSON.parse(body);
  } catch (parseError) {
    console.error(parseError.message);
    return;
  }

  const characterRequests = film.characters.map((characterUrl) => {
    return new Promise((resolve, reject) => {
      request(characterUrl, (characterError, characterResponse,
        characterBody) => {
        if (characterError) {
          reject(characterError);
          return;
        }

        if (!characterResponse || characterResponse.statusCode !== 200) {
          reject(new Error('Impossible de récupérer un personnage.'));
          return;
        }

        try {
          resolve(JSON.parse(characterBody).name);
        } catch (parseError) {
          reject(parseError);
        }
      });
    });
  });

  Promise.all(characterRequests)
    .then((names) => names.forEach((name) => console.log(name)))
    .catch((requestError) => console.error(requestError.message));
});
