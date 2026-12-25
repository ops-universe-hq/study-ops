import os
import sys

# Increase recursion depth just in case
sys.setrecursionlimit(3000)

def solve(alpha, beta, a):
    MOD = 1000000009

    a = sorted(a)
    n = len(a)

    # Memoization tables
    count = [[-1] * n for _ in range(n)]
    total_val = [[-1] * n for _ in range(n)]

    # Precompute prefix sums for array a modulo MOD
    sum_a = [0] * n
    curr = 0
    for idx in range(n):
        curr = (curr + a[idx]) % MOD
        sum_a[idx] = curr

    def get_sum(i, j):
        if i > j:
            return 0
        if i == 0:
            return sum_a[j]
        return (sum_a[j] - sum_a[i - 1] + MOD) % MOD

    def get_count(i, j):
        if i > j:
            return 1
        if count[i][j] != -1:
            return count[i][j]

        cnt = 0
        for root in range(i, j + 1):
            left_cnt = get_count(i, root - 1)
            right_cnt = get_count(root + 1, j)
            cnt = (cnt + left_cnt * right_cnt) % MOD

        count[i][j] = cnt
        return cnt

    def get_total(i, j):
        if i > j:
            return 0
        if total_val[i][j] != -1:
            return total_val[i][j]

        tot = 0
        for root in range(i, j + 1):
            left_cnt = get_count(i, root - 1)
            right_cnt = get_count(root + 1, j)

            left_tot = get_total(i, root - 1)
            right_tot = get_total(root + 1, j)

            S_L = get_sum(i, root - 1)
            S_R = get_sum(root + 1, j)

            # For elements in left subtree, their depth increases by 1 relative to root.
            # Liking contribution:
            # Even level -> multiply by alpha
            # Odd level -> multiply by -beta
            # So a value v at even level gives alpha * v, at odd level gives -beta * v.
            # When we go down one level, even becomes odd and odd becomes even.
            # Wait, the problem says: Root is level 0 (even).
            # Left/Right children are level 1 (odd).
            # Grandchildren are level 2 (even), etc.
            # Thus, for any subtree rooted at `root`, its children's levels are opposite to root's level.
            # If root is at level L (0, 2, 4... even), its children are at level L+1 (odd).
            # The contribution of a subtree when it is attached as a child:
            # Let F(subtree) be the liking sum inside the subtree when its root is considered at level 0.
            # If the subtree's root is actually at level K:
            # If K is even:
            #   Root is even -> +alpha * root
            #   Left/Right children are odd -> contribution from subtree if its root was even becomes odd terms and odd becomes even terms.
            # Actually, standard DP approach for Roy and Alpha Beta Trees:
            # Let T(i, j) be the sum of likings of all BSTs formed by elements a[i...j], assuming the root of this BST is at level 0.
            # Wait, the level parity flips at each step.
            # Let's use the standard recurrence:
            # Total(i, j) = sum over root in [i, j] of:
            #   root_val * alpha (since root is at level 0)
            #   + left_tot * right_cnt (Wait, left subtree is at level 1 (odd). Liking of left subtree when shifted by 1 level:
            #     If original liking was (even_sum * alpha - odd_sum * beta), shifting all levels by 1 swaps even and odd roles!
            #     So new liking becomes (odd_sum_orig * alpha - even_sum_orig * beta).
            #     However, we can also maintain sum of elements at even levels and odd levels separately, OR use the linearity:
            #     Actually, a simpler formulation:
            #     Let's define:
            #     E(i, j) = sum of even level values in BSTs of a[i..j] assuming root is at level 0.
            #     O(i, j) = sum of odd level values in BSTs of a[i..j] assuming root is at level 0.
            #     Then Liking = alpha * E(i, j) - beta * O(i, j).
            #     When we descend to left/right children (level 1), their levels become:
            #     original even levels become odd, original odd levels become even.
            #     So E_new = O_old + root_val (if root is level 0, root is even, so root goes to E. Wait, root is at level 0, so root is added to E).
            #     Let's define for a range [i, j] assuming root at level 0:
            #     E(i, j) = sum over root of [ a[root] * left_cnt * right_cnt + left_O * right_cnt + right_O * left_cnt ]
            #     O(i, j) = sum over root of [ left_E * right_cnt + right_E * left_cnt ]
            #     Let's double check:
            #     Root is at level 0 (even), so root contributes to E.
            #     Left and right children are at level 1 (odd), so their internal even levels become odd levels of the whole tree, and their internal odd levels become even levels of the whole tree!
            #     Yes! Because children are at level 1, everything inside the left subtree has its depth increased by 1.
            #     So internal even levels of left subtree are at depth 1 + 2k = odd, so they contribute to O of the whole tree.
            #     Internal odd levels of left subtree are at depth 1 + (2k+1) = even, so they contribute to E of the whole tree.
            #     Therefore:
            #     E(i, j) = sum_{root} [ a[root] * left_cnt * right_cnt + left_O(i, root-1) * right_cnt + right_O(root+1, j) * left_cnt ]
            #     O(i, j) = sum_{root} [ left_E(i, root-1) * right_cnt + right_E(root+1, j) * left_cnt ]
            #     And we need alpha * E(0, n-1) - beta * O(0, n-1).
            #     Since we need both E and O, we can compute them together or memoize both!
            pass

    # Let's implement E and O memoization tables
    E_mem = [[-1] * n for _ in range(n)]
    O_mem = [[-1] * n for _ in range(n)]

    def get_EO(i, j):
        if i > j:
            return 0, 0
        if E_mem[i][j] != -1:
            return E_mem[i][j], O_mem[i][j]

        E_tot = 0
        O_tot = 0

        for root in range(i, j + 1):
            left_cnt = get_count(i, root - 1)
            right_cnt = get_count(root + 1, j)

            left_E, left_O = get_EO(i, root - 1)
            right_E, right_O = get_EO(root + 1, j)

            val = a[root] % MOD

            # E contribution from root
            root_E = (val * left_cnt) % MOD * right_cnt % MOD

            # E contribution from subtrees (their odd levels become even)
            sub_E = (left_O * right_cnt + right_O * left_cnt) % MOD

            # O contribution from subtrees (their even levels become odd)
            sub_O = (left_E * right_cnt + right_E * left_cnt) % MOD

            E_tot = (E_tot + root_E + sub_E) % MOD
            O_tot = (O_tot + sub_O) % MOD

        E_mem[i][j] = E_tot
        O_mem[i][j] = O_tot
        return E_tot, O_tot

    E_val, O_val = get_EO(0, n - 1)
    ans = (alpha * E_val - beta * O_val) % MOD
    return (ans % MOD + MOD) % MOD

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        first_multiple_input = input().rstrip().split()

        alpha = int(first_multiple_input[0])

        beta = int(first_multiple_input[1])

        a = list(map(int, input().rstrip().split()))

        result = solve(alpha, beta, a)

        fptr.write(str(result) + '\n')

    fptr.close()
