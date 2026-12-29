---
title: Valid Parentheses
platform: leetcode
number: 20
difficulty: Easy
topics: [Stack, Strings]
pattern: Stack
time: O(n)
space: O(n)
url: https://leetcode.com/problems/valid-parentheses/
solutions:
  - { file: solution.py, origin: unknown }
  - { file: alternates/solution_2.py, origin: unknown }
  - { file: alternates/solution_3.py, origin: unknown }
  - { file: alternates/solution_4.py, origin: unknown }
---

## Summary

Determine whether a string made of round, square, and curly brackets is properly matched and closed in the right order.

## Approach

Use a stack to keep track of opening brackets that have not been closed yet:

1. Scan the string one character at a time.
2. When you see an opening bracket (`(`, `[`, or `{`), push it onto the stack.
3. When you see a closing bracket (`)`, `]`, or `}`), check the top of the stack:
   - If the stack is empty or the top bracket is not the matching opener, return `False` right away.
   - Otherwise, pop the matching opener off the stack.
4. After processing every character, return `True` only if the stack is empty. Any leftover opening brackets mean something was never closed.

## Complexity

- Time: O(n), where n is the length of the string. Each character is visited once, and each bracket is pushed and popped at most once.
- Space: O(n) in the worst case, when every character is an opening bracket and remains on the stack.
