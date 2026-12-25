import math
import os
import random
import re
import sys

def crosswordPuzzle(crossword, words):
    grid = [list(row) for row in crossword]
    word_list = words.split(';')

    def get_slots(g):
        slots = []
        # Horizontal slots
        for r in range(10):
            c = 0
            while c < 10:
                if g[r][c] == '-':
                    start = c
                    while c < 10 and g[r][c] == '-':
                        c += 1
                    length = c - start
                    if length > 1:
                        slots.append(('H', r, start, length))
                else:
                    c += 1
        # Vertical slots
        for c in range(10):
            r = 0
            while r < 10:
                if g[r][c] == '-':
                    start = r
                    while r < 10 and g[r][c] == '-':
                        r += 1
                    length = r - start
                    if length > 1:
                        slots.append(('V', start, c, length))
                else:
                    r += 1
        return slots

    slots = get_slots(grid)

    def solve(word_idx):
        if word_idx == len(word_list):
            return True

        word = word_list[word_idx]

        for i, (direction, r, c, length) in enumerate(slots):
            if length != len(word):
                continue

            # Check if this slot can fit the word
            can_fit = True
            placed = []
            if direction == 'H':
                for j in range(length):
                    if grid[r][c + j] != '-' and grid[r][c + j] != word[j]:
                        can_fit = False
                        break
                    placed.append((r, c + j, grid[r][c + j]))
            else:
                for j in range(length):
                    if grid[r + j][c] != '-' and grid[r + j][c] != word[j]:
                        can_fit = False
                        break
                    placed.append((r + j, c, grid[r + j][c]))

            if can_fit:
                # Place the word
                if direction == 'H':
                    for j in range(length):
                        grid[r][c + j] = word[j]
                else:
                    for j in range(length):
                        grid[r + j][c] = word[j]

                # Temporarily remove this slot from consideration
                next_slots = slots[:i] + slots[i+1:]

                if solve(word_idx + 1):
                    return True

                # Backtrack
                if direction == 'H':
                    for pr, pc, val in placed:
                        grid[pr][pc] = val
                else:
                    for pr, pc, val in placed:
                        grid[pr][pc] = val

        return False

    solve(0)
    return ["".join(row) for row in grid]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    crossword = []

    for _ in range(10):
        crossword_item = input()
        crossword.append(crossword_item)

    words = input()

    result = crosswordPuzzle(crossword, words)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
