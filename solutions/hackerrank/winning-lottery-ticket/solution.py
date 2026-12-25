#!/bin/python3

import math
import os
import random
import re
import sys
from collections import defaultdict

def winningLotteryTicket(tickets):
    mask_counts = defaultdict(int)

    for ticket in tickets:
        mask = 0
        for char in ticket:
            mask |= (1 << (ord(char) - ord('0')))
        mask_counts[mask] += 1

    full_mask = (1 << 10) - 1
    ans = 0

    masks = list(mask_counts.keys())

    for i in range(len(masks)):
        m1 = masks[i]
        c1 = mask_counts[m1]

        if m1 == full_mask:
            ans += c1 * (c1 - 1) // 2

        for j in range(i + 1, len(masks)):
            m2 = masks[j]
            if (m1 | m2) == full_mask:
                ans += c1 * mask_counts[m2]

    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    tickets = []

    for _ in range(n):
        tickets_item = input()
        tickets.append(tickets_item)

    result = winningLotteryTicket(tickets)

    fptr.write(str(result) + '\n')

    fptr.close()
