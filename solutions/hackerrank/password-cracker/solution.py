#!/bin/python3

import math
import os
import random
import re
import sys

def passwordCracker(passwords, loginAttempt):
    pass_set = set(passwords)
    n = len(loginAttempt)

    # dp[i] will store a list of passwords that form loginAttempt[i:] if possible, else None
    # We can compute this backwards from n down to 0 to avoid recursion depth issues.
    dp = [None] * (n + 1)
    dp[n] = []

    for i in range(n - 1, -1, -1):
        # Optimization: only check prefixes that are in our password set
        for p in pass_set:
            if loginAttempt.startswith(p, i):
                next_idx = i + len(p)
                if dp[next_idx] is not None:
                    dp[i] = [p] + dp[next_idx]
                    break

    if dp[0] is None:
        return 'WRONG PASSWORD'
    else:
        return ' '.join(dp[0])

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        passwords = input().rstrip().split()

        loginAttempt = input()

        result = passwordCracker(passwords, loginAttempt)

        fptr.write(result + '\n')

    fptr.close()
