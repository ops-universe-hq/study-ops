import { LIBRARY } from './library';
import type { Problem, Feature } from './types';

// Samples from geekforgeek-ops and hackerRank-ops, shown until those platforms are in solutions/.
// Summaries are in the project's own words; difficulty and tags are filled in by hand.
const SAMPLES: Problem[] = [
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

// Problems with a description come first, then the drafts.
export const PROBLEMS: Problem[] = [...LIBRARY.filter(p => p.summary), ...SAMPLES, ...LIBRARY.filter(p => !p.summary)];

export const FEATURE: Feature = { id: 'p-leetcode-longest-substring-without-repeating-characters', example: 'dvdf' };
