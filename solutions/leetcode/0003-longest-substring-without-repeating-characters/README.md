---
title: Longest Substring Without Repeating Characters
platform: leetcode
number: 3
difficulty: Medium
topics: [Strings, Hash]
pattern: Sliding window
time: O(n)
space: O(k), where k is the size of the character set
url: https://leetcode.com/problems/longest-substring-without-repeating-characters/
synonyms: [longest unique substring, longest substring with distinct characters]
related: []
solutions:
  - { file: solution.py, language: python, author: ankit-parekh-io, origin: unknown }
  - { file: alternates/solution_2.py, language: python, author: ankit-parekh-io, origin: unknown }
---

## Summary

Find the length of the longest stretch of a string in which no character appears twice.

## Approach

Keep a window with no repeated characters and remember where each character was last seen.
Move the right end one step at a time. If the new character is already in the window, move the
left end just past its previous position. Record the longest window seen.

## Complexity

- Time: O(n). Each character is visited once.
- Space: O(k), where k is the size of the character set.
