#!/bin/python3

import math
import os
import random
import re
import sys

class TrieNode:
    __slots__ = ('children', 'indices')
    def __init__(self):
        self.children = [None, None]
        self.indices = []

def xorKey(x, queries):
    root = TrieNode()
    for idx, val in enumerate(x):
        curr = root
        for i in range(14, -1, -1):
            bit = (val >> i) & 1
            if not curr.children[bit]:
                curr.children[bit] = TrieNode()
            curr = curr.children[bit]
            curr.indices.append(idx + 1)

    results = []
    for a, l, r in queries:
        curr = root
        ans = 0
        for i in range(14, -1, -1):
            bit = (a >> i) & 1
            desired = 1 - bit
            if curr.children[desired]:
                node = curr.children[desired]
                import bisect
                left_idx = bisect.bisect_left(node.indices, l)
                right_idx = bisect.bisect_right(node.indices, r)
                if left_idx < right_idx:
                    ans |= (1 << i)
                    curr = node
                else:
                    curr = curr.children[bit]
            else:
                curr = curr.children[bit]
        results.append(ans)
    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        q = int(first_multiple_input[1])

        x = list(map(int, input().rstrip().split()))

        queries = []

        for _ in range(q):
            queries.append(list(map(int, input().rstrip().split())))

        result = xorKey(x, queries)

        fptr.write('\n'.join(map(str, result)))
        fptr.write('\n')

    fptr.close()
