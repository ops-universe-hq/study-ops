#!/bin/python3

import math
import os
import random
import re
import sys

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

def noPrefix(words):
    root = TrieNode()
    for word in words:
        curr = root
        has_new_node = False
        if curr.is_end:
            print("BAD SET")
            print(word)
            return

        for char in word:
            if char not in curr.children:
                curr.children[char] = TrieNode()
                has_new_node = True
            curr = curr.children[char]
            if curr.is_end:
                print("BAD SET")
                print(word)
                return

        curr.is_end = True
        if not has_new_node:
            print("BAD SET")
            print(word)
            return

    print("GOOD SET")

if __name__ == '__main__':
    n = int(input().strip())

    words = []

    for _ in range(n):
        words_item = input()
        words.append(words_item)

    noPrefix(words)
