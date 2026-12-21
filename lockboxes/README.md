#!/usr/bin/python3
# Lockboxes

`0-lockboxes.py` defines `canUnlockAll(boxes)`, which determines whether
every box can be opened starting from the initially unlocked box `0`.
Keys that do not correspond to a box are ignored.

The function traverses reachable boxes iteratively. It runs in `O(n + k)`
time, where `n` is the number of boxes and `k` is the number of keys
examined, and uses `O(n)` auxiliary space.
