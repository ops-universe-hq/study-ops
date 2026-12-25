// A sample of real solutions from the three source repos (leetcode-ops, geekforgeek-ops,
// hackerRank-ops). Summaries are written in the project's own words; difficulty and tags on
// GeeksforGeeks and HackerRank entries are filled in by hand until the importer reads them.
import type { Problem, Feature } from './types';

export const PROBLEMS: Problem[] = [
  {
    "id": "p-leetcode-two-sum",
    "platform": "leetcode",
    "num": 1,
    "title": "Two Sum",
    "diff": "Easy",
    "topics": [
      "Arrays",
      "Hash"
    ],
    "pattern": "Hashing",
    "langs": [
      "cpp"
    ],
    "time": "O(n log n)",
    "summary": "Find the two numbers in an array that add up to a target, and return their positions.",
    "url": "https://leetcode.com/problems/two-sum/"
  },
  {
    "id": "p-leetcode-longest-substring-without-repeating-characters",
    "platform": "leetcode",
    "num": 3,
    "title": "Longest Substring Without Repeating Characters",
    "diff": "Medium",
    "topics": [
      "Strings",
      "Hash"
    ],
    "pattern": "Sliding window",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Find the length of the longest stretch of a string in which no character appears twice.",
    "url": "https://leetcode.com/problems/longest-substring-without-repeating-characters/"
  },
  {
    "id": "p-leetcode-reverse-integer",
    "platform": "leetcode",
    "num": 7,
    "title": "Reverse Integer",
    "diff": "Medium",
    "topics": [
      "Math"
    ],
    "pattern": "Digit math",
    "langs": [
      "cpp",
      "py"
    ],
    "time": "O(log n)",
    "summary": "Reverse the digits of a signed 32-bit number, returning 0 if the result would overflow.",
    "url": "https://leetcode.com/problems/reverse-integer/"
  },
  {
    "id": "p-leetcode-palindrome-number",
    "platform": "leetcode",
    "num": 9,
    "title": "Palindrome Number",
    "diff": "Easy",
    "topics": [
      "Math"
    ],
    "pattern": "Digit math",
    "langs": [
      "cpp",
      "py"
    ],
    "time": "O(log n)",
    "summary": "Decide whether a number reads the same forwards and backwards without turning it into a string.",
    "url": "https://leetcode.com/problems/palindrome-number/"
  },
  {
    "id": "p-leetcode-roman-to-integer",
    "platform": "leetcode",
    "num": 13,
    "title": "Roman to Integer",
    "diff": "Easy",
    "topics": [
      "Strings",
      "Hash"
    ],
    "pattern": "Hashing",
    "langs": [
      "cpp",
      "py"
    ],
    "time": "O(n)",
    "summary": "Convert a Roman numeral into an integer, handling the subtractive pairs like IV and CM.",
    "url": "https://leetcode.com/problems/roman-to-integer/"
  },
  {
    "id": "p-leetcode-reverse-nodes-in-k-group",
    "platform": "leetcode",
    "num": 25,
    "title": "Reverse Nodes in k-Group",
    "diff": "Hard",
    "topics": [
      "Linked list"
    ],
    "pattern": "Two pointers",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Reverse a linked list k nodes at a time, leaving any short tail as it is.",
    "url": "https://leetcode.com/problems/reverse-nodes-in-k-group/"
  },
  {
    "id": "p-leetcode-search-in-rotated-sorted-array",
    "platform": "leetcode",
    "num": 33,
    "title": "Search in Rotated Sorted Array",
    "diff": "Medium",
    "topics": [
      "Arrays",
      "Binary search"
    ],
    "pattern": "Binary search",
    "langs": [
      "cpp"
    ],
    "time": "O(log n)",
    "summary": "Find a target in a sorted array that has been rotated at an unknown pivot.",
    "url": "https://leetcode.com/problems/search-in-rotated-sorted-array/"
  },
  {
    "id": "p-leetcode-trapping-rain-water",
    "platform": "leetcode",
    "num": 42,
    "title": "Trapping Rain Water",
    "diff": "Hard",
    "topics": [
      "Arrays"
    ],
    "pattern": "Two pointers",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Work out how much water is held between bars of different heights after rain.",
    "url": "https://leetcode.com/problems/trapping-rain-water/"
  },
  {
    "id": "p-leetcode-group-anagrams",
    "platform": "leetcode",
    "num": 49,
    "title": "Group Anagrams",
    "diff": "Medium",
    "topics": [
      "Strings",
      "Hash"
    ],
    "pattern": "Hashing",
    "langs": [
      "py"
    ],
    "time": "O(n log n)",
    "summary": "Group words that are rearrangements of each other.",
    "url": "https://leetcode.com/problems/group-anagrams/"
  },
  {
    "id": "p-leetcode-n-queens-ii",
    "platform": "leetcode",
    "num": 52,
    "title": "N-Queens II",
    "diff": "Hard",
    "topics": [
      "Backtracking"
    ],
    "pattern": "Backtracking",
    "langs": [
      "py"
    ],
    "time": "O(n²) or more",
    "summary": "Count the ways to place n queens on an n by n board so that none attack each other.",
    "url": "https://leetcode.com/problems/n-queens-ii/"
  },
  {
    "id": "p-leetcode-scramble-string",
    "platform": "leetcode",
    "num": 87,
    "title": "Scramble String",
    "diff": "Hard",
    "topics": [
      "Strings",
      "Dynamic programming"
    ],
    "pattern": "Interval DP",
    "langs": [
      "py"
    ],
    "time": "O(n²) or more",
    "summary": "Decide whether one string can be produced from another by recursively swapping split halves.",
    "url": "https://leetcode.com/problems/scramble-string/"
  },
  {
    "id": "p-leetcode-binary-tree-level-order-traversal",
    "platform": "leetcode",
    "num": 102,
    "title": "Binary Tree Level Order Traversal",
    "diff": "Medium",
    "topics": [
      "Trees"
    ],
    "pattern": "BFS",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "List the values of a binary tree level by level, from the root down.",
    "url": "https://leetcode.com/problems/binary-tree-level-order-traversal/"
  },
  {
    "id": "p-leetcode-linked-list-cycle",
    "platform": "leetcode",
    "num": 141,
    "title": "Linked List Cycle",
    "diff": "Easy",
    "topics": [
      "Linked list"
    ],
    "pattern": "Two pointers",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Detect whether a linked list loops back on itself.",
    "url": "https://leetcode.com/problems/linked-list-cycle/"
  },
  {
    "id": "p-leetcode-lru-cache",
    "platform": "leetcode",
    "num": 146,
    "title": "LRU Cache",
    "diff": "Medium",
    "topics": [
      "Design",
      "Hash",
      "Linked list"
    ],
    "pattern": "Hashing",
    "langs": [
      "cpp"
    ],
    "time": "O(1)",
    "summary": "Build a fixed-size cache that evicts the least recently used key, with constant-time get and put.",
    "url": "https://leetcode.com/problems/lru-cache/"
  },
  {
    "id": "p-leetcode-reverse-linked-list",
    "platform": "leetcode",
    "num": 206,
    "title": "Reverse Linked List",
    "diff": "Easy",
    "topics": [
      "Linked list"
    ],
    "pattern": "Two pointers",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Reverse a singly linked list in place.",
    "url": "https://leetcode.com/problems/reverse-linked-list/"
  },
  {
    "id": "p-leetcode-lowest-common-ancestor-of-a-binary-tree",
    "platform": "leetcode",
    "num": 236,
    "title": "Lowest Common Ancestor of a Binary Tree",
    "diff": "Medium",
    "topics": [
      "Trees"
    ],
    "pattern": "DFS",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Find the deepest node that has both given nodes in its subtree.",
    "url": "https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/"
  },
  {
    "id": "p-leetcode-ipo",
    "platform": "leetcode",
    "num": 502,
    "title": "IPO",
    "diff": "Hard",
    "topics": [
      "Heap",
      "Greedy"
    ],
    "pattern": "Greedy",
    "langs": [
      "py"
    ],
    "time": "O(n log n)",
    "summary": "Pick at most k projects to maximise final capital when each needs a minimum capital to start.",
    "url": "https://leetcode.com/problems/ipo/"
  },
  {
    "id": "p-leetcode-diameter-of-binary-tree",
    "platform": "leetcode",
    "num": 543,
    "title": "Diameter of Binary Tree",
    "diff": "Easy",
    "topics": [
      "Trees"
    ],
    "pattern": "DFS",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Find the longest path between any two nodes of a binary tree.",
    "url": "https://leetcode.com/problems/diameter-of-binary-tree/"
  },
  {
    "id": "p-leetcode-permutation-in-string",
    "platform": "leetcode",
    "num": 567,
    "title": "Permutation in String",
    "diff": "Medium",
    "topics": [
      "Strings",
      "Hash"
    ],
    "pattern": "Sliding window",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Check whether any rearrangement of one string appears as a block inside another.",
    "url": "https://leetcode.com/problems/permutation-in-string/"
  },
  {
    "id": "p-leetcode-binary-search",
    "platform": "leetcode",
    "num": 704,
    "title": "Binary Search",
    "diff": "Easy",
    "topics": [
      "Arrays",
      "Binary search"
    ],
    "pattern": "Binary search",
    "langs": [
      "cpp",
      "py"
    ],
    "time": "O(log n)",
    "summary": "Return the index of a target in a sorted array, or -1 if it is missing.",
    "url": "https://leetcode.com/problems/binary-search/"
  },
  {
    "id": "p-gfg-height-of-heap",
    "platform": "gfg",
    "num": null,
    "title": "Height of Heap",
    "diff": "Easy",
    "topics": [
      "Heap"
    ],
    "pattern": "Heap",
    "langs": [
      "cpp"
    ],
    "time": "O(1)",
    "summary": "Work out the height of a complete binary heap from its number of nodes.",
    "url": "https://www.geeksforgeeks.org/problems/height-of-heap5025/1"
  },
  {
    "id": "p-gfg-word-ladder",
    "platform": "gfg",
    "num": null,
    "title": "Word Ladder",
    "diff": "Hard",
    "topics": [
      "Graph",
      "Strings"
    ],
    "pattern": "BFS",
    "langs": [
      "py"
    ],
    "time": "O(n²) or more",
    "summary": "Find the fewest one-letter changes that turn a start word into a target word using a word list.",
    "url": "https://www.geeksforgeeks.org/problems/word-ladder/1"
  },
  {
    "id": "p-gfg-alien-dictionary",
    "platform": "gfg",
    "num": null,
    "title": "Alien Dictionary",
    "diff": "Hard",
    "topics": [
      "Graph"
    ],
    "pattern": "Topological sort",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Recover the letter order of an unknown alphabet from a sorted list of its words.",
    "url": "https://www.geeksforgeeks.org/problems/"
  },
  {
    "id": "p-gfg-articulation-point",
    "platform": "gfg",
    "num": null,
    "title": "Articulation Point",
    "diff": "Hard",
    "topics": [
      "Graph"
    ],
    "pattern": "DFS",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Find the vertices whose removal splits a graph into more pieces.",
    "url": "https://www.geeksforgeeks.org/problems/articulation-point2616/1"
  },
  {
    "id": "p-gfg-minimum-platforms",
    "platform": "gfg",
    "num": null,
    "title": "Minimum Platforms",
    "diff": "Medium",
    "topics": [
      "Greedy",
      "Sorting"
    ],
    "pattern": "Two pointers",
    "langs": [
      "py"
    ],
    "time": "O(n log n)",
    "summary": "Find how many station platforms are needed so that no train ever waits.",
    "url": "https://www.geeksforgeeks.org/problems/minimum-platforms-1587115620/1"
  },
  {
    "id": "p-gfg-longest-consecutive-subsequence",
    "platform": "gfg",
    "num": null,
    "title": "Longest Consecutive Subsequence",
    "diff": "Medium",
    "topics": [
      "Hash",
      "Arrays"
    ],
    "pattern": "Hashing",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Find the longest run of consecutive integers hidden in an unsorted array.",
    "url": "https://www.geeksforgeeks.org/problems/longest-consecutive-subsequence2449/1"
  },
  {
    "id": "p-gfg-subarrays-with-sum-k",
    "platform": "gfg",
    "num": null,
    "title": "Subarrays with Sum K",
    "diff": "Medium",
    "topics": [
      "Hash",
      "Arrays"
    ],
    "pattern": "Prefix sum",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Count the contiguous subarrays that add up to exactly k.",
    "url": "https://www.geeksforgeeks.org/problems/subarrays-with-sum-k/1"
  },
  {
    "id": "p-gfg-overlapping-intervals",
    "platform": "gfg",
    "num": null,
    "title": "Overlapping Intervals",
    "diff": "Medium",
    "topics": [
      "Arrays",
      "Sorting"
    ],
    "pattern": "Merge intervals",
    "langs": [
      "py"
    ],
    "time": "O(n log n)",
    "summary": "Merge every set of intervals that overlap.",
    "url": "https://www.geeksforgeeks.org/problems/overlapping-intervals--170633/1"
  },
  {
    "id": "p-gfg-leaders-in-an-array",
    "platform": "gfg",
    "num": null,
    "title": "Leaders in an Array",
    "diff": "Easy",
    "topics": [
      "Arrays"
    ],
    "pattern": "Suffix scan",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "List every element that is at least as large as everything to its right.",
    "url": "https://www.geeksforgeeks.org/problems/leaders-in-an-array-1587115620/1"
  },
  {
    "id": "p-gfg-max-circular-subarray-sum",
    "platform": "gfg",
    "num": null,
    "title": "Max Circular Subarray Sum",
    "diff": "Hard",
    "topics": [
      "Arrays",
      "Dynamic programming"
    ],
    "pattern": "Kadane's algorithm",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Find the largest subarray sum when the array wraps around at its end.",
    "url": "https://www.geeksforgeeks.org/problems/max-circular-subarray-sum-1587115620/1"
  },
  {
    "id": "p-gfg-0-1-knapsack-problem",
    "platform": "gfg",
    "num": null,
    "title": "0-1 Knapsack Problem",
    "diff": "Medium",
    "topics": [
      "Dynamic programming"
    ],
    "pattern": "Knapsack",
    "langs": [
      "cpp"
    ],
    "time": "O(n²) or more",
    "summary": "Choose items to fit a weight limit for the greatest total value, each item used once at most.",
    "url": "https://www.geeksforgeeks.org/problems/0-1-knapsack-problem0945/1"
  },
  {
    "id": "p-gfg-boolean-parenthesization",
    "platform": "gfg",
    "num": null,
    "title": "Boolean Parenthesization",
    "diff": "Hard",
    "topics": [
      "Dynamic programming"
    ],
    "pattern": "Interval DP",
    "langs": [
      "py"
    ],
    "time": "O(n²) or more",
    "summary": "Count the ways to bracket a true and false expression so that it evaluates to true.",
    "url": "https://www.geeksforgeeks.org/problems/boolean-parenthesization5610/1"
  },
  {
    "id": "p-gfg-maximum-rectangular-area-in-a-histogram",
    "platform": "gfg",
    "num": null,
    "title": "Maximum Rectangular Area in a Histogram",
    "diff": "Hard",
    "topics": [
      "Stack"
    ],
    "pattern": "Monotonic stack",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Find the largest rectangle that fits under a histogram.",
    "url": "https://www.geeksforgeeks.org/problems/"
  },
  {
    "id": "p-gfg-smallest-window-with-all-characters",
    "platform": "gfg",
    "num": null,
    "title": "Smallest Window with All Characters",
    "diff": "Hard",
    "topics": [
      "Strings",
      "Hash"
    ],
    "pattern": "Sliding window",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Find the shortest part of a string that contains every character of a second string.",
    "url": "https://www.geeksforgeeks.org/problems/smallest-window-in-a-string-containing-all-the-characters-of-another-string-1587115621/1"
  },
  {
    "id": "p-gfg-largest-bst-subtree",
    "platform": "gfg",
    "num": null,
    "title": "Largest BST Subtree",
    "diff": "Medium",
    "topics": [
      "Trees"
    ],
    "pattern": "DFS",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Find the size of the largest subtree that is also a valid binary search tree.",
    "url": "https://www.geeksforgeeks.org/problems/largest-bst/1"
  },
  {
    "id": "p-gfg-find-missing-and-repeating",
    "platform": "gfg",
    "num": null,
    "title": "Find Missing and Repeating",
    "diff": "Medium",
    "topics": [
      "Bit manipulation",
      "Arrays"
    ],
    "pattern": "XOR trick",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "In an array of 1 to n, find the number that appears twice and the one that is missing.",
    "url": "https://www.geeksforgeeks.org/problems/find-missing-and-repeating2512/1"
  },
  {
    "id": "p-gfg-word-break-check",
    "platform": "gfg",
    "num": null,
    "title": "Word Break Check",
    "diff": "Medium",
    "topics": [
      "Strings",
      "Dynamic programming"
    ],
    "pattern": "Dynamic programming",
    "langs": [
      "py"
    ],
    "time": "O(n²) or more",
    "summary": "Decide whether a string can be split into words from a dictionary.",
    "url": "https://www.geeksforgeeks.org/problems/word-break1352/1"
  },
  {
    "id": "p-hackerrank-array-manipulation",
    "platform": "hackerrank",
    "num": null,
    "title": "Array Manipulation",
    "diff": "Hard",
    "topics": [
      "Arrays"
    ],
    "pattern": "Prefix sum",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Apply many range additions to an array and report the largest value at the end.",
    "url": "https://www.hackerrank.com/challenges/array-manipulation/problem"
  },
  {
    "id": "p-hackerrank-poisonous-plants",
    "platform": "hackerrank",
    "num": null,
    "title": "Poisonous Plants",
    "diff": "Hard",
    "topics": [
      "Stack"
    ],
    "pattern": "Monotonic stack",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Count the days until no plant has more pesticide than the plant to its left.",
    "url": "https://www.hackerrank.com/challenges/poisonous-plants/problem"
  },
  {
    "id": "p-hackerrank-min-max-riddle",
    "platform": "hackerrank",
    "num": null,
    "title": "Min Max Riddle",
    "diff": "Medium",
    "topics": [
      "Stack"
    ],
    "pattern": "Monotonic stack",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "For every window size, find the largest of the window minimums.",
    "url": "https://www.hackerrank.com/challenges/min-max-riddle/problem"
  },
  {
    "id": "p-hackerrank-diagonal-difference",
    "platform": "hackerrank",
    "num": null,
    "title": "Diagonal Difference",
    "diff": "Easy",
    "topics": [
      "Matrix"
    ],
    "pattern": "Single pass",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Return the absolute difference between the sums of a square matrix’s two diagonals.",
    "url": "https://www.hackerrank.com/challenges/diagonal-difference/problem"
  },
  {
    "id": "p-hackerrank-mini-max-sum",
    "platform": "hackerrank",
    "num": null,
    "title": "Mini-Max Sum",
    "diff": "Easy",
    "topics": [
      "Arrays"
    ],
    "pattern": "Single pass",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Find the smallest and largest sums of four out of five numbers.",
    "url": "https://www.hackerrank.com/challenges/mini-max-sum/problem"
  },
  {
    "id": "p-hackerrank-max-array-sum",
    "platform": "hackerrank",
    "num": null,
    "title": "Max Array Sum",
    "diff": "Medium",
    "topics": [
      "Dynamic programming"
    ],
    "pattern": "Dynamic programming",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Find the largest sum of a subset with no two neighbouring elements.",
    "url": "https://www.hackerrank.com/challenges/max-array-sum/problem"
  },
  {
    "id": "p-hackerrank-abbreviation",
    "platform": "hackerrank",
    "num": null,
    "title": "Abbreviation",
    "diff": "Medium",
    "topics": [
      "Strings",
      "Dynamic programming"
    ],
    "pattern": "Dynamic programming",
    "langs": [
      "py"
    ],
    "time": "O(n²) or more",
    "summary": "Decide whether one string can become another by capitalising some letters and deleting the remaining lowercase ones.",
    "url": "https://www.hackerrank.com/challenges/abbr/problem"
  },
  {
    "id": "p-hackerrank-candies",
    "platform": "hackerrank",
    "num": null,
    "title": "Candies",
    "diff": "Medium",
    "topics": [
      "Greedy",
      "Arrays"
    ],
    "pattern": "Two passes",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Hand out the fewest candies so that a higher-rated child always gets more than a lower-rated neighbour.",
    "url": "https://www.hackerrank.com/challenges/candies/problem"
  },
  {
    "id": "p-hackerrank-climbing-the-leaderboard",
    "platform": "hackerrank",
    "num": null,
    "title": "Climbing the Leaderboard",
    "diff": "Medium",
    "topics": [
      "Arrays",
      "Binary search"
    ],
    "pattern": "Binary search",
    "langs": [
      "py"
    ],
    "time": "O(n log n)",
    "summary": "Report a player’s dense rank after each new score.",
    "url": "https://www.hackerrank.com/challenges/climbing-the-leaderboard/problem"
  },
  {
    "id": "p-hackerrank-bigger-is-greater",
    "platform": "hackerrank",
    "num": null,
    "title": "Bigger is Greater",
    "diff": "Medium",
    "topics": [
      "Strings"
    ],
    "pattern": "Next permutation",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Find the next lexicographically greater rearrangement of a word.",
    "url": "https://www.hackerrank.com/challenges/bigger-is-greater/problem"
  },
  {
    "id": "p-hackerrank-fraudulent-activity-notifications",
    "platform": "hackerrank",
    "num": null,
    "title": "Fraudulent Activity Notifications",
    "diff": "Medium",
    "topics": [
      "Sorting"
    ],
    "pattern": "Counting sort",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Count the days spending reaches twice the median of the previous days.",
    "url": "https://www.hackerrank.com/challenges/fraudulent-activity-notifications/problem"
  },
  {
    "id": "p-hackerrank-roads-and-libraries",
    "platform": "hackerrank",
    "num": null,
    "title": "Roads and Libraries",
    "diff": "Medium",
    "topics": [
      "Graph"
    ],
    "pattern": "Union find",
    "langs": [
      "py"
    ],
    "time": "O(n)",
    "summary": "Give every city library access for the least total cost.",
    "url": "https://www.hackerrank.com/challenges/torque-and-development/problem"
  },
  {
    "id": "p-hackerrank-maximizing-xor",
    "platform": "hackerrank",
    "num": null,
    "title": "Maximizing XOR",
    "diff": "Easy",
    "topics": [
      "Bit manipulation"
    ],
    "pattern": "Bit tricks",
    "langs": [
      "cpp"
    ],
    "time": "O(n²) or more",
    "summary": "Find the largest XOR of any two numbers in a range.",
    "url": "https://www.hackerrank.com/challenges/maximizing-xor/problem"
  },
  {
    "id": "p-hackerrank-sales-by-match",
    "platform": "hackerrank",
    "num": null,
    "title": "Sales by Match",
    "diff": "Easy",
    "topics": [
      "Hash"
    ],
    "pattern": "Hashing",
    "langs": [
      "cpp"
    ],
    "time": "O(n)",
    "summary": "Count how many matching pairs of socks can be made from a pile.",
    "url": "https://www.hackerrank.com/challenges/sock-merchant/problem"
  }
];

export const FEATURE: Feature = {
  "id": "p-leetcode-longest-substring-without-repeating-characters",
  "example": "dvdf",
  "approach": [
    "Keep a window of characters, from left to right, that holds no repeats, and a set of what is inside it.",
    "Move right one step at a time. If the new character is already in the window, drop characters from the left until it is not.",
    "Add the new character and record the window length if it is the longest so far."
  ],
  "why": "Each character enters the window once and leaves it at most once, so the work is linear in the length of the string.",
  "time": "O(n)",
  "space": "O(k), where k is the size of the character set",
  "code": {
    "cpp": "class Solution {\npublic:\n    int lengthOfLongestSubstring(string s) {\n        unordered_set<char> window;\n\n        int left = 0;\n        int maxLength = 0;\n\n        for (int right = 0; right < s.size(); right++) {\n\n            // Shrink the window until duplicate is removed\n            while (window.count(s[right])) {\n                window.erase(s[left]);\n                left++;\n            }\n\n            // Add current character\n            window.insert(s[right]);\n\n            // Update answer\n            maxLength = max(maxLength, right - left + 1);\n        }\n\n        return maxLength;\n    }\n};",
    "py": "class Solution:\n    def lengthOfLongestSubstring(self, s: str) -> int:\n        window = set()\n        left = best = 0\n        for right, ch in enumerate(s):\n            # Shrink the window until the duplicate is gone\n            while ch in window:\n                window.remove(s[left])\n                left += 1\n            window.add(ch)\n            best = max(best, right - left + 1)\n        return best",
    "js": "/**\n * @param {string} s\n * @return {number}\n */\nfunction lengthOfLongestSubstring(s) {\n  const window = new Set();\n  let left = 0, best = 0;\n  for (let right = 0; right < s.length; right++) {\n    // Shrink the window until the duplicate is gone\n    while (window.has(s[right])) {\n      window.delete(s[left]);\n      left++;\n    }\n    window.add(s[right]);\n    best = Math.max(best, right - left + 1);\n  }\n  return best;\n}\n\nmodule.exports = { lengthOfLongestSubstring };",
    "java": "class Solution {\n    public int lengthOfLongestSubstring(String s) {\n        Set<Character> window = new HashSet<>();\n        int left = 0, best = 0;\n        for (int right = 0; right < s.length(); right++) {\n            char c = s.charAt(right);\n            // Shrink the window until the duplicate is gone\n            while (window.contains(c)) {\n                window.remove(s.charAt(left));\n                left++;\n            }\n            window.add(c);\n            best = Math.max(best, right - left + 1);\n        }\n        return best;\n    }\n}"
  }
};
