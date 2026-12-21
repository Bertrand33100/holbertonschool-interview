#!/usr/bin/python3
"""Determine whether all boxes can be unlocked."""


def canUnlockAll(boxes):
    """Return True if every box is reachable from box zero."""
    if not boxes:
        return True

    opened = [False] * len(boxes)
    opened[0] = True
    pending = [0]

    while pending:
        box = pending.pop()
        for key in boxes[box]:
            if key < len(boxes) and not opened[key]:
                opened[key] = True
                pending.append(key)

    return all(opened)
