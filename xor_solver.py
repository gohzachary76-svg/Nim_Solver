def can_win_fast(piles):
    total = 0
    for pile_index in range(0, len(piles)):
        total = total^piles[pile_index]
    if total != 0:
        return True
    else:
        return False

print(can_win_fast((8, 10, 30, 72, 39, 18, 3)))