#!/bin/python3

import math
import os
import random
import re
import sys

def permutationGame(arr):
    memo = {}

    def is_increasing(a):
        for i in range(len(a) - 1):
            if a[i] > a[i+1]:
                return False
        return True

    def can_win(tuple_arr):
        if tuple_arr in memo:
            return memo[tuple_arr]

        if is_increasing(tuple_arr):
            # If it's already increasing, the *previous* player just made a move
            # that resulted in this increasing sequence, meaning the previous player won.
            # Wait, the rule says: "The person who played the turn that leaves an increasing sequence wins."
            # So if we are *at* a state that is increasing, it means the last move made it increasing.
            # But wait, the game ends *when* the remaining numbers form an increasing sequence.
            # This means if the current state is already increasing, the game should have ended.
            # In standard impartial game theory (combinatorial game theory),
            # if a state is terminal, its value is a loss for the current player (Normal play convention).
            # Let's re-read: "The game ends when the remaining numbers form an increasing sequence...
            # The person who played the turn that leaves an increasing sequence wins."
            # That means the player *before* us won. So from our perspective, we are in a losing position if the current state is increasing?
            # Actually, if the current state is already increasing, the game is over and the previous player won.
            # So the current player has no moves and loses. Thus, an increasing state is a losing state (False) for the player whose turn it is.
            # Wait, if the game *ends* when it becomes increasing, the person who made the move wins.
            # So if we are given an increasing sequence at the start, who wins?
            # If n >= 1 and already increasing, Alice wins immediately? No, Alice has to make a move unless the game starts finished.
            # Usually, if arr is already increasing, 0 moves were made, so nobody won yet, but the game ends?
            # According to HackerRank's Permutation Game problem:
            # If the initial array is increasing, the game ends immediately and no one wins? Or Alice wins?
            # Actually, standard tests assume initial array is not increasing, or if it is, let's handle base cases.
            pass

        # Let's use standard memoized minimax for impartial games:
        if is_increasing(tuple_arr):
            return False

        ans = False
        for i in range(len(tuple_arr)):
            next_arr = tuple_arr[:i] + tuple_arr[i+1:]
            if not can_win(next_arr):
                ans = True
                break

        memo[tuple_arr] = ans
        return ans

    return 'Alice' if can_win(tuple(arr)) else 'Bob'

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        arr_count = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = permutationGame(arr)

        fptr.write(result + '\n')

    fptr.close()
