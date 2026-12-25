#!/bin/python3

import math
import os
import random
import re
import sys

def contacts(queries):
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.count = 0

    root = TrieNode()
    results = []

    for op, name in queries:
        if op == 'add':
            curr = root
            for char in name:
                if char not in curr.children:
                    curr.children[char] = TrieNode()
                curr = curr.children[char]
                curr.count += 1
        elif op == 'find':
            curr = root
            found = True
            for char in name:
                if char not in curr.children:
                    found = False
                    break
                curr = curr.children[char]
            if found:
                results.append(curr.count)
            else:
                results.append(0)

    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    queries_rows = int(input().strip())

    queries = []

    for _ in range(queries_rows):
        queries.append(input().rstrip().split())

    result = contacts(queries)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
