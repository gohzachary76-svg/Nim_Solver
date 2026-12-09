# Nim Solver

Decides whether the player to move in a game of Nim can force a win. I solve the game two ways and check that they agree: a brute-force search of the whole game tree, and the XOR rule (Bouton's theorem).

> **Why I built this:** Inspired by 2swap's YouTube video 'I Solved Connect 4' I decided to attempt to solve a different, albeit much simpler, game myself and landed on Nim. I first wrote a brute-force solver, which I then used to check the XOR shortcut for hundreds of random positions.

## The game

There are several piles of objects. Players take turns removing any positive number of objects from a single pile, and the player who takes the last object wins (normal play).

## Two approaches

### 1. Brute force (`brute_force_solver.py`)

`can_win(piles)` uses recursion to search every possible move:

- A position with no objects left is a **loss** for the player to move.
- Any other position is a **win** if at least one move leads to a position that is a loss for the opponent. Otherwise it is a loss.

Results are stored in a dictionary (memoisation), so no position is evaluated twice. Without memoisation the game tree grows far too quickly to search.

### 2. The XOR rule (`xor_solver.py`)

`can_win_fast(piles)` computes the **nim-sum**, which is the bitwise XOR of all the pile sizes:

```
8 ⊕ 10 ⊕ 30 ⊕ 72 ⊕ 39 ⊕ 18 ⊕ 3 = 98 ≠ 0  →  first player wins
```

**Bouton's theorem:** the player to move can force a win **if and only if** the nim-sum is not zero. This takes one pass over the piles, compared with an exponential search.

## Verification

`brute_force_solver.py` generates **999 random positions** (2–5 piles, each with 1–20 objects) and checks that the brute-force answer matches the XOR rule for every one.

```
$ python3 brute_force_solver.py
All success
```

All 999 positions agree. Brute force takes about 20 seconds; the XOR check is effectively instant.

## Running it

Only standard-library Python 3 is needed.

```bash
python3 brute_force_solver.py   # random cross-check: brute force vs XOR rule
python3 xor_solver.py           # XOR rule on an example position
```
