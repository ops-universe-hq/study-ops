from typing import List

class Solution:
    def assignElements(self, groups: List[int], elements: List[int]) -> List[int]:
        max_val = max(groups)

        # min_idx[v] will store the smallest index j such that elements[j] divides v
        # Initialize with infinity
        min_idx = {}

        for j, el in enumerate(elements):
            if el <= max_val and el not in min_idx:
                min_idx[el] = j

        # Sieve to find the minimum index element for each multiple up to max_val
        # best[v] stores the minimum index for value v
        best = {}
        for el, j in min_idx.items():
            if el not in best or j < best[el]:
                best[el] = j

        # For each number present in groups, we can find its divisors
        # But since max_val <= 10^5, we can precompute the best for all numbers up to max_val using harmonic series.

        ans_map = {}

        # To optimize, we can iterate through all potential element values present in elements
        # and update their multiples.

        # Actually, let's build an array `div_idx` of size max_val + 1 initialized to infinity.
        div_idx = [float('inf')] * (max_val + 1)

        # Since multiple elements can have the same value, we only care about the first occurrence.
        val_to_min_idx = {}
        for j, el in enumerate(elements):
            if el <= max_val:
                if el not in val_to_min_idx:
                    val_to_min_idx[el] = j
                else:
                    if j < val_to_min_idx[el]:
                        val_to_min_idx[el] = j

        for val, j in val_to_min_idx.items():
            if j < div_idx[val]:
                div_idx[val] = j

        # Harmonic series update
        for val in val_to_min_idx:
            j = val_to_min_idx[val]
            curr = val
            while curr <= max_val:
                if j < div_idx[curr]:
                    div_idx[curr] = j
                curr += val

        result = []
        for g in groups:
            idx = div_idx[g]
            if idx == float('inf'):
                result.append(-1)
            else:
                result.append(idx)

        return result
