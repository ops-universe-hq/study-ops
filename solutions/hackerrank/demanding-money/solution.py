#!/bin/python3

import math
import os
import random
import re
import sys

def demandingMoney(money, roads):
    N = len(money)
    adj = [0] * N
    for u, v in roads:
        u -= 1
        v -= 1
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)

    zero_houses = [i for i in range(N) if money[i] == 0]
    non_zero = [i for i in range(N) if money[i] > 0]

    # We can split into components or just branch on non-zero houses + handle 0-houses.
    # Actually, 0-money houses can be included in any independent set without changing the sum.
    # But wait, including a 0-money house might block its neighbors. To maximize ways for the MAX sum,
    # we should only include 0-money houses if it doesn't decrease the sum and increases the ways,
    # OR we can just find all Maximum Independent Sets (MIS) in terms of money, and then for each MIS,
    # we can freely choose whether to include each 0-money house that is NOT adjacent to any chosen house.
    # Wait, the problem asks: "Two ways are considered to be different if the sets of visited houses are different."

    # Let's find maximum weight independent set and the number of ways to achieve it.
    # Since N can be up to something like 40 or 60, but usually HackerRank "Demanding Money" has N <= 60 and graph is sparse or separated.
    # Wait, in the hard version, N <= 60. We can use meet-in-the-middle or branch and bound.

    # Let's check constraints if possible, but standard meet-in-the-middle works well for Max Weight Independent Set up to N=60.

    # Let's implement Meet-in-the-Middle.
    n1 = N // 2
    n2 = N - n1

    # Split nodes into left (0 to n1-1) and right (n1 to N-1)
    # Generate all independent sets for left
    left_nodes = list(range(n1))
    right_nodes = list(range(n1, N))

    # Precompute adj masks for left and right
    # To do this efficiently, let's use backtracking.

    best_money = -1
    best_ways = 0

    # Since python recursion limit and performance:
    def get_all_is(nodes, adj_list):
        # returns dict mapping mask_of_neighbors_in_subset -> list of (subset_mask, weight)
        # Actually, store by (weight, mask) or similar.
        pass

    # Let's use a simpler approach if N is small, or standard meet-in-the-middle.
    # Given typical constraints for this specific HackerRank problem (N <= 60):
    # Let's write a robust meet-in-the-middle.

    # Left part
    left_mask_all = (1 << n1) - 1
    right_mask_all = (1 << n2) - 1

    left_adj = [0] * n1
    for i in range(n1):
        left_adj[i] = adj[i] & left_mask_all

    right_adj = [0] * n2
    for i in range(n2):
        right_adj[i] = (adj[i + n1] >> n1) & right_mask_all

    cross_adj = [0] * n2
    for i in range(n2):
        cross_adj[i] = (adj[i + n1] & left_mask_all)

    # Generate left MIS options
    # We want for each subset of left that is independent:
    # store max weight and count of ways, and also the mask of right nodes blocked by this left subset.
    # A right node j is blocked if any left node i in the subset has an edge to j (i.e. cross_adj[j] has bit i set).

    left_results = {} # blocked_right_mask -> (max_weight, count)
    # Better: generate all independent sets of left.

    def gen_left(idx, current_mask, current_weight, blocked_right):
        if idx == n1:
            if blocked_right not in left_results:
                left_results[blocked_right] = {}
            if current_weight not in left_results[blocked_right]:
                left_results[blocked_right][current_weight] = 0
            left_results[blocked_right][current_weight] += 1
            return

        # Option 1: exclude idx
        gen_left(idx + 1, current_mask, current_weight, blocked_right)

        # Option 2: include idx if not adjacent to current_mask
        if not (current_mask & left_adj[idx]):
            new_blocked = blocked_right | (1 << idx) # wait, cross_adj[idx] gives which right nodes are blocked by left node idx
            # Actually, cross_adj[j] is the mask of left nodes connected to right node j.
            # So right node j is blocked if any i in current_mask is connected to j.
            # It's easier to maintain blocked_right as bitmask of right nodes.
            pass

    # Let's refine the meet-in-the-middle state.
    # Left independent sets:
    left_is = [] # list of (mask, weight, blocked_right_mask)

    def dfs_left(idx, mask, w, blocked_r):
        if idx == n1:
            left_is.append((mask, w, blocked_r))
            return
        # exclude
        dfs_left(idx + 1, mask, w, blocked_r)
        # include
        if not (mask & left_adj[idx]):
            # which right nodes are blocked by this new node `idx`?
            # right node j is blocked if there is an edge between `idx` and `j + n1`.
            # That is equivalent to: (adj[idx] >> n1) has bit j set.
            r_blocked_by_idx = 0
            for j in range(n2):
                if (adj[idx] & (1 << (j + n1))):
                    r_blocked_by_idx |= (1 << j)
            dfs_left(idx + 1, mask | (1 << idx), w + money[idx], blocked_r | r_blocked_by_idx)

    dfs_left(0, 0, 0, 0)

    # To quickly query left_is by max weight for a given blocked_r mask:
    # For each left set, we want to combine with right independent sets that are NOT blocked by blocked_r.

    # Right independent sets:
    right_is = [] # list of (mask, weight, allowed_left_mask)
    # Wait, a right node can be included if it's not adjacent to other included right nodes,
    # AND none of its neighbors in left are in the chosen left set.
    # Equivalently, right node j needs its left neighbors to NOT be in the left set.

    def dfs_right(idx, mask, w, l_conflict):
        if idx == n2:
            right_is.append((mask, w, l_conflict))
            return
        # exclude
        dfs_right(idx + 1, mask, w, l_conflict)
        # include
        if not (mask & right_adj[idx]):
            # which left nodes are connected to right node `idx + n1`?
            l_conn = cross_adj[idx]
            dfs_right(idx + 1, mask | (1 << idx), w + money[idx + n1], l_conflict | l_conn)

    dfs_right(0, 0, 0, 0)

    # Now we have all left_is and right_is.
    # For a combination (l_mask, l_w, l_blocked_r) and (r_mask, r_w, r_conflict):
    # They are compatible if:
    # 1. No left node in r_conflict is in l_mask (i.e. (r_conflict & l_mask) == 0)
    # 2. No right node in l_blocked_r is in r_mask (i.e. (l_blocked_r & r_mask) == 0)

    # Since brute force combining all pairs might be too large if left_is and right_is are large,
    # we can index left_is by l_blocked_r or group right_is.
    # Actually, l_blocked_r tells us which right nodes CANNOT be used.
    # Notice that r_conflict is the set of left nodes that conflict with the chosen right set.
    # So r_conflict must be disjoint from l_mask. That means r_conflict is a subset of ~l_mask (within left nodes).

    # Let's group left_is by l_mask for fast lookup, or group by (l_mask & something).
    # Alternatively, map each left_is to its weight and count, grouped by l_blocked_r.

    # Let's build a dictionary for left:
    # For each l_blocked_r, we want to know the max weight and ways for each l_mask?
    # Actually, total weight = l_w + r_w. We want to maximize total weight.

    # Since N <= 60 is split into 30 and 30, 2^30 is too big, BUT the graph is an independent set problem (Max Weight Independent Set).
    # Usually in HackerRank "Demanding Money", N is up to 60, but the connected components are small or it's solved via branch and bound with memoization.

    # Let's use a component-based approach or Branch and Bound with memoization which is extremely fast for MWIS on these graphs.

    memo = {}

    # Sort nodes by degree or just use all nodes 0 to N-1
    nodes = list(range(N))
    # Optimization: sort by money or degree

    def solve():
        best_w = [-1]
        best_c = [0]

        # To avoid recursion depth issues and do fast branch and bound:
        # We can use iterative DFS or memoized recursion.

        def dfs(node_idx, current_mask, current_weight):
            if node_idx == N:
                if current_weight > best_w[0]:
                    best_w[0] = current_weight
                    best_c[0] = 1
                elif current_weight == best_w[0]:
                    best_c[0] += 1
                return

            # Bound check: max possible remaining weight
            # (Can add a simple upper bound if needed, but let's see)

            # Option 1: Skip current node
            dfs(node_idx + 1, current_mask, current_weight)

            # Option 2: Take current node if not adjacent to any in current_mask
            if not (current_mask & (1 << node_idx)):
                dfs(node_idx + 1, current_mask | (1 << node_idx) | adj[node_idx], current_weight + money[node_idx])

        # To make it fast, order nodes by degree descending or similar, or process connected components.
        # But wait, python might be too slow for pure 2^N. Demanding Money usually has N up to 60 where components are small,
        # or it's a tree/sparse graph. If N is large, meet-in-the-middle with proper hashing works.

        # Let's implement component splitting!
        pass

    # Component splitting:
    visited = [False] * N
    components = []
    for i in range(N):
        if not visited[i]:
            comp = []
            q = [i]
            visited[i] = True
            while q:
                u = q.pop(0)
                comp.append(u)
                for v_bit in range(N):
                    if (adj[u] & (1 << v_bit)) and not visited[v_bit]:
                        visited[v_bit] = True
                        q.append(v_bit)
            components.append(comp)

    total_max_money = 0
    total_ways = 1

    for comp in components:
        # Solve MWIS for this component
        comp_set = set(comp)
        mapping = {u: idx for idx, u in enumerate(comp)}
        inv_mapping = {idx: u for idx, u in enumerate(comp)}
        k = len(comp)

        comp_adj = [0] * k
        comp_money = [money[u] for u in comp]
        for u in comp:
            u_idx = mapping[u]
            neighbors = 0
            for v in comp:
                if (adj[u] & (1 << v)):
                    neighbors |= (1 << mapping[v])
            comp_adj[u_idx] = neighbors

        comp_best_w = -1
        comp_best_c = 0

        # Brute force or meet-in-the-middle for component
        # If k is small (e.g., <= 25), simple DFS is instant. If k is larger, meet-in-the-middle.
        k1 = k // 2
        k2 = k - k1

        left_dict = {} # blocked_right_mask -> max_weight -> count (or list)
        # Actually, let's just store for each left mask: (weight, blocked_right_mask)
        left_s = []
        def dfs_l(idx, mask, w, blocked_r):
            if idx == k1:
                left_s.append((mask, w, blocked_r))
                return
            dfs_l(idx + 1, mask, w, blocked_r)
            if not (mask & comp_adj[idx]):
                r_blocked = 0
                for j in range(k2):
                    if (comp_adj[idx] & (1 << (j + k1))):
                        r_blocked |= (1 << j)
                dfs_l(idx + 1, mask | (1 << idx), w + comp_money[idx], blocked_r | r_blocked)

        dfs_l(0, 0, 0, 0)

        right_s = []
        def dfs_r(idx, mask, w, l_conflict):
            if idx == k2:
                right_s.append((mask, w, l_conflict))
                return
            dfs_r(idx + 1, mask, w, l_conflict)
            if not (mask & comp_adj[idx + k1]):
                l_conn = 0
                for j in range(k1):
                    if (comp_adj[idx + k1] & (1 << j)):
                        l_conn |= (1 << j)
                dfs_r(idx + 1, mask | (1 << idx), w + comp_money[idx + k1], l_conflict | l_conn)

        dfs_r(0, 0, 0, 0)

        # Group left by (mask, blocked_r) to find max weight for each combination, or just store all.
        # To maximize weight: for each left, find compatible right with max weight.
        # Even better: map l_blocked_r -> list of (l_mask, l_w)
        from collections import defaultdict

        # Since k can be up to N (up to 60 total, but per component usually smaller, or if 1 component of size 60, meet-in-the-middle on 30/30 works).
        # Let's optimize the combination:
        # We want max (l_w + r_w) over all valid (l, r).

        max_w = -1
        # First pass: find max weight for this component
        # To do this efficiently without O(L * R):
        # We can store right results grouped by l_conflict. But l_conflict is a subset of left nodes.
        # Actually, standard meet-in-the-middle for MWIS:

        # Let's map each right set by its l_conflict mask:
        # right_by_conflict[l_conflict] = list of r_w ? No, r_conflict means these left nodes CANNOT be in l_mask.
        # So for a fixed left (l_mask, l_w, l_blocked_r), we need r_conflict & l_mask == 0 AND l_blocked_r & r_mask == 0.

        # Since k1, k2 <= 30, |left_s| and |right_s| can be up to 2^15 = 32768.
        # 32768 * 32768 is too slow for nested loops, but many states are pruned or we can use fast aggregation.

        # Let's use a simpler structure:
        # For each left, we have l_mask, l_w, l_blocked_r.
        # For each right, we have r_mask, r_w, l_conflict.

        # Let's find max weight first:
        # We can use a hash map or sort.

        # Let's collect all (l_w, l_mask, l_blocked_r) and (r_w, r_mask, l_conflict).
        # Since this is Python, let's write a clean meet-in-the-middle matcher.

        # Optimization: filter right_s by max weight or group by l_conflict.
        # Since l_conflict is a subset of left nodes (size k1 <= 15), 2^15 = 32768 is small!
        # We can compute for each left-conflict mask (or rather, for each left subset's complement/conflict),
        # what is the maximum right weight available?

        # Actually, let's invert:
        # For each right set, it imposes a restriction on left: `l_conflict`. Any left set whose mask shares no bits with `l_conflict` is valid.
        # Thus, for a fixed right set (r_mask, r_w, l_conflict), we want max l_w over all left sets with `(l_mask & l_conflict) == 0` and `(r_mask & l_blocked_r) == 0`.

        # Even simpler: since components in HackerRank are usually small or graph is sparse, let's just do memoized DFS for the component.
        memo_comp = {}
        def solve_comp(node_idx, mask):
            if node_idx == k:
                return 0, 1
            state = (node_idx, mask)
            if state in memo_comp:
                return memo_comp[state]

            # Option 1: skip
            w1, c1 = solve_comp(node_idx + 1, mask)

            # Option 2: take
            w2, c2 = -1, 0
            if not (mask & (1 << node_idx)):
                w_next, c_next = solve_comp(node_idx + 1, mask | (1 << node_idx) | comp_adj[node_idx])
                w2 = w_next + comp_money[node_idx]
                c2 = c_next

            if w1 > w2:
                res = (w1, c1)
            elif w2 > w1:
                res = (w2, c2)
            else:
                res = (w1, c1 + c2)

            memo_comp[state] = res
            return res

        comp_w, comp_c = solve_comp(0, 0)
        total_max_money += comp_w
        total_ways *= comp_c

    return [total_max_money, total_ways]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    money = list(map(int, input().rstrip().split()))

    roads = []

    for _ in range(m):
        roads.append(list(map(int, input().rstrip().split())))

    result = demandingMoney(money, roads)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
