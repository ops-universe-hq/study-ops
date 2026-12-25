// Words that mean the same thing in search. If a problem mentions one term in a group, searching any
// other term in that group finds it too. Case, spaces and hyphens never matter, so list each term once.
export const SYNONYMS: string[][] = [
  ['dynamic programming', 'dp', 'memoization', 'memoisation', 'tabulation'],
  ['bfs', 'breadth first search'],
  ['dfs', 'depth first search'],
  ['bst', 'binary search tree'],
  ['two pointers', '2 pointers', 'two pointer'],
  ['sliding window', 'window sliding'],
  ['hash', 'hashing', 'hash map', 'hash table', 'hash set'],
  ['heap', 'priority queue'],
  ['union find', 'disjoint set', 'dsu'],
  ['topological sort', 'topological order', 'topo sort'],
  ['monotonic stack', 'monotone stack'],
  ['prefix sum', 'cumulative sum', 'running sum'],
  ['bit manipulation', 'bitwise', 'bitmask'],
  ['xor', 'exclusive or'],
  ['matrix', 'grid', '2d array'],
  ['sorting', 'sort', 'sorted'],
  ['kadanes algorithm', 'maximum subarray'],
  ['max', 'maximum', 'maximise', 'maximize', 'maximising', 'maximizing', 'largest', 'greatest', 'biggest', 'highest'],
  ['min', 'minimum', 'minimise', 'minimize', 'smallest', 'fewest', 'least', 'lowest'],
  ['sum', 'total', 'add up'],
  ['rearrangement', 'permutation', 'anagram'],
  ['two', '2'],
];

// Other names for the sample problems, by id. Problems in solutions/ list theirs under `synonyms`.
export const ALIASES: Record<string, string[]> = {
  'p-gfg-articulation-point': ['cut vertex'],
  'p-gfg-minimum-platforms': ['train platforms', 'railway station'],
  'p-gfg-longest-consecutive-subsequence': ['longest consecutive sequence'],
  'p-gfg-subarrays-with-sum-k': ['subarray sum equals k'],
  'p-gfg-overlapping-intervals': ['merge intervals'],
  'p-gfg-max-circular-subarray-sum': ['maximum sum circular subarray'],
  'p-gfg-0-1-knapsack-problem': ['zero one knapsack'],
  'p-gfg-maximum-rectangular-area-in-a-histogram': ['largest rectangle in histogram'],
  'p-gfg-smallest-window-with-all-characters': ['minimum window substring'],
  'p-hackerrank-array-manipulation': ['difference array', 'range update'],
  'p-hackerrank-max-array-sum': ['house robber', 'maximum sum of non adjacent elements'],
  'p-hackerrank-candies': ['candy'],
  'p-hackerrank-bigger-is-greater': ['next permutation'],
  'p-hackerrank-sales-by-match': ['sock merchant'],
};
