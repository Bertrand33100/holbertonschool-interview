#!/usr/bin/python3
"""Détermine le gagnant de plusieurs manches du jeu des nombres premiers."""


def isWinner(x, nums):
    """Retourne le joueur ayant remporté le plus de manches.

    Renvoie None en cas d'égalité.
    """
    if x <= 0 or not nums:
        return None

    limite = max(nums[:x])
    est_premier = [True] * (limite + 1)
    if limite >= 0:
        est_premier[0] = False
    if limite >= 1:
        est_premier[1] = False

    # Le crible marque tous les multiples des nombres premiers.
    for nombre in range(2, int(limite ** 0.5) + 1):
        if est_premier[nombre]:
            for multiple in range(nombre * nombre, limite + 1, nombre):
                est_premier[multiple] = False

    # Le préfixe donne le nombre de coups possibles pour chaque valeur de n.
    nombre_premiers = [0] * (limite + 1)
    for nombre in range(1, limite + 1):
        nombre_premiers[nombre] = (
            nombre_premiers[nombre - 1] + est_premier[nombre]
        )

    victoires_maria = 0
    victoires_ben = 0
    for n in nums[:x]:
        if nombre_premiers[n] % 2:
            victoires_maria += 1
        else:
            victoires_ben += 1

    if victoires_maria > victoires_ben:
        return "Maria"
    if victoires_ben > victoires_maria:
        return "Ben"
    return None
