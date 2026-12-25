#!/bin/python3

import math
import os
import random
import re
import sys

def separateNumbers(s):
    n = len(s)
    # The first number can be at most half the length of s (plus maybe 1 digit, but
    # since numbers grow, the first number must have length <= n // 2).
    for i in range(1, n // 2 + 1):
        if s[0] == '0':
            break

        first_num_str = s[:i]
        first_num = int(first_num_str)

        current_num = first_num
        constructed = first_num_str

        while len(constructed) < n:
            current_num += 1
            constructed += str(current_num)

        if constructed == s:
            print(f"YES {first_num}")
            return

    print("NO")

if __name__ == '__main__':
    q = int(input().strip())

    for q_itr in range(q):
        s = input()

        separateNumbers(s)
