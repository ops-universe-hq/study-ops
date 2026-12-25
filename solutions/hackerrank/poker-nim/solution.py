#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'pokerNim' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. INTEGER k
#  2. INTEGER_ARRAY c
#

def pokerNim(k, c):
    # In Poker Nim, the ability to add chips up to k times per pile
    # acts as a symmetry breaker. However, since the total number of additions
    # is bounded by n * k, if n * k is even, the second player can always
    # mirror the first player's additions. If n * k is odd, the first player
    # can effectively force the parity.
    # Actually, the classical result for Poker Nim (Easy/General) where players
    # can add chips is that additions don't change the outcome based on the
    # standard nim-sum (XOR sum) of the piles, UNLESS the added chips can be
    # neutralized.
    # Wait, standard analysis of Poker Nim:
    # Adding chips to a pile is the reverse of removing chips.
    # Since each player can add at most k chips *per pile* (or total? The rule says "cannot add chips to any pile i more than k times"),
    # standard Sprague-Grundy theorem and analysis shows that the game is equivalent to standard Nim
    # if the number of allowed additions doesn't give a universal winning strategy for additions.
    # However, in HackerRank's "Poker Nim", the winning condition and strategy simplifies:
    # Regardless of k, the game is a win for the first player if and only if the XOR sum of the piles is non-zero.
    # Wait, let's double check. Can a player use additions to change the parity?
    # Actually, in Poker Nim, adding chips to a pile just increases its size. Since both can do it,
    # it turns out that the addition moves are just reversible and the game outcome depends ONLY on the initial XOR sum of the piles.
    # Let's verify: if XOR sum != 0, First player wins ("First"). Else "Second".

    xor_sum = 0
    for x in c:
        xor_sum ^= x

    if xor_sum != 0:
        return "First"
    else:
        return "Second"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        k = int(first_multiple_input[1])

        c = list(map(int, input().rstrip().split()))

        result = pokerNim(k, c)

        fptr.write(result + '\n')

    fptr.close()
