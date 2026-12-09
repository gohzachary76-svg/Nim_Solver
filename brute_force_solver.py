
cache = {}
import random
failure = 0

def can_win(piles):
    if piles in cache:
        return cache[piles]
    if sum(piles) == 0:
        cache[piles] = False
        return False
    else:
        for pile_index in range(len(piles)):
            for amount_to_remove in range(1, piles[pile_index] + 1):
                piles_list = list(piles)
                piles_list[pile_index] = piles_list[pile_index] - amount_to_remove
                new_piles = tuple(piles_list)
                if can_win(new_piles) == False:
                  cache[piles] = True
                  return True
        cache[piles] = False
        return False

def can_win_fast(piles):
    total = 0
    for pile_index in range(0, len(piles)):
        total = total^piles[pile_index]
    if total != 0:
        return True
    else:
        return False

for i in range(1, 1000):
    piles_list = []
    num_piles = random.randint(2, 5)
    for j in range(num_piles):
        piles_list.append(random.randint(1, 20))
    piles = tuple(piles_list)
    if can_win(piles) != can_win_fast(piles):
        print("Failure")
        failure = failure + 1

if failure == 0:
    print("All success")

