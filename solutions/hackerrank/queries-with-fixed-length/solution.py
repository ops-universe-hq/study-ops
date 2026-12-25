#!/bin/python3

import math
import os
import random
import re
import sys

def solve(arr, queries):
    n = len(arr)

    # Monotonic stack to find previous and next greater elements
    left = [-1] * n
    right = [n] * n
    stack = []

    for i in range(n):
        while stack and arr[stack[-1]] <= arr[i]:
            stack.pop()
        if stack:
            left[i] = stack[-1]
        stack.append(i)

    stack = []
    for i in range(n - 1, -1, -1):
        while stack and arr[stack[-1]] < arr[i]:
            stack.pop()
        if stack:
            right[i] = stack[-1]
        stack.append(i)

    # max_d[d] will store the minimum of maximums for subarrays of length d
    # d goes from 1 to n
    # A sliding window size d for which arr[i] is the maximum covers a length of (right[i] - left[i] - 1).
    # Specifically, any window of length `len_w` where right[i] - left[i] - 1 >= len_w >= i - left[i] and right[i] - 1 - i >= 0 etc.
    # More precisely, arr[i] is the maximum for any subarray of length d that contains arr[i] and is strictly within (left[i], right[i]).
    # The minimum length of such a subarray is 1 (if we just take [arr[i]]), but wait:
    # A subarray of length d containing arr[i] must start at index `s` and end at `s + d - 1` such that `left[i] < s <= i` and `i <= s + d - 1 < right[i]`.
    # The possible lengths d for which arr[i] is the maximum of *some* subarray of length d:
    # The maximum possible length of a subarray where arr[i] is the maximum is `right[i] - left[i] - 1`.
    # For any length `d` from 1 up to `right[i] - left[i] - 1`, can we always find a subarray of length `d` containing `i`?
    # Yes, we can slide a window of length `d` containing `i` within `(left[i], right[i])`.
    # Thus, arr[i] is a candidate for the maximum of a subarray of length `d` for all `1 <= d <= right[i] - left[i] - 1`.
    # Therefore, min_max[d] can be updated with arr[i] for all `d` up to `right[i] - left[i] - 1`.
    # Since we want the minimum over all possible starting positions, we want `min_max[d] = min(arr[i] for all i where right[i] - left[i] - 1 >= d)`.

    max_d = n
    ans_for_d = [float('inf')] * (n + 1)

    for i in range(n):
        length = right[i] - left[i] - 1
        ans_for_d[length] = min(ans_for_d[length], arr[i])

    # If a value is valid for length L, it is also valid for any length < L because any window of length L contains a window of smaller length.
    # Wait, no. If arr[i] is the maximum for a window of length L, is it the maximum for smaller windows?
    # If arr[i] is the max for length L, then in any smaller window contained inside that L-window, arr[i] (or another element) is the max.
    # Actually, the property is: ans_for_d[d] is the minimum of max over all windows of length d.
    # If a window of length L has max M, a subwindow of length d < L also has some max, which is <= M? No, subwindow max is <= window max.
    # So min(max of subwindows of length d) <= min(max of windows of length L) for d < L?
    # Let's check: larger windows have larger or equal maximums.
    # So if we increase d, the minimum possible maximum can only increase.
    # Thus, ans_for_d[d] should be monotonically non-decreasing with d.
    # But wait, our construction `ans_for_d[length] = min(..., arr[i])` associates arr[i] with its *maximum possible* valid length `length = right[i] - left[i] - 1`.
    # An element arr[i] is the maximum for all lengths `1` to `right[i] - left[i] - 1`.
    # So arr[i] should be considered for all `d <= right[i] - left[i] - 1`.
    # To compute this efficiently:
    # We can propagate from right to left: ans_for_d[d] = min(ans_for_d[d], ans_for_d[d+1])?
    # Let's trace: if arr[i] is the max for length L, it is also the max for length L-1, etc.
    # So `ans_for_d[d]` should be $\le$ arr[i] for all $d \le \text{right}[i] - \text{left}[i] - 1$.
    # This means we can just accumulate from right to left:
    # `res[d] = min(res[d], res[d+1])` at the end.

    res = [float('inf')] * (n + 1)
    for i in range(n):
        length = right[i] - left[i] - 1
        res[length] = min(res[length], arr[i])

    for d in range(n - 1, 0, -1):
        res[d] = min(res[d], res[d + 1])

    return [res[d] for d in queries]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    q = int(first_multiple_input[1])

    arr = list(map(int, input().rstrip().split()))

    queries = []

    for _ in range(q):
        queries_item = int(input().strip())
        queries.append(queries_item)

    result = solve(arr, queries)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
