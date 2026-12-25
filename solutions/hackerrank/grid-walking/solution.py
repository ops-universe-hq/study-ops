import math
import os
import random
import re
import sys

def gridWalking(m, x, D):
    MOD = 10**9 + 7
    n = len(x)

    # Precompute combinations C(s, k)
    C = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        C[i][0] = 1
        for j in range(1, i + 1):
            C[i][j] = (C[i-1][j-1] + C[i-1][j]) % MOD

    # W[i][steps] = number of valid paths of length 'steps' in dimension i starting at x[i]
    W = []
    for i in range(n):
        limit = D[i]
        start = x[i]
        # dp[step][pos]
        dp = [0] * (limit + 1)
        dp[start] = 1

        dim_ways = [0] * (m + 1)
        dim_ways[0] = 1

        for step in range(1, m + 1):
            new_dp = [0] * (limit + 1)
            for pos in range(1, limit + 1):
                if dp[pos] == 0:
                    continue
                if pos > 1:
                    new_dp[pos - 1] = (new_dp[pos - 1] + dp[pos]) % MOD
                if pos < limit:
                    new_dp[pos + 1] = (new_dp[pos + 1] + dp[pos]) % MOD
            dp = new_dp
            dim_ways[step] = sum(dp) % MOD
        W.append(dim_ways)

    # DP over dimensions to distribute 'm' steps among 'n' dimensions
    # dp_dims[dim_idx][steps_used]
    dp_dims = [0] * (m + 1)
    dp_dims[0] = 1

    for i in range(n):
        new_dp_dims = [0] * (m + 1)
        for s1 in range(m + 1):
            if dp_dims[s1] == 0:
                continue
            for s2 in range(m + 1 - s1):
                ways = (W[i][s2] * C[s1 + s2][s1]) % MOD
                new_dp_dims[s1 + s2] = (new_dp_dims[s1 + s2] + dp_dims[s1] * ways) % MOD
        dp_dims = new_dp_dims

    return dp_dims[m]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        m = int(first_multiple_input[1])

        x = list(map(int, input().rstrip().split()))

        D = list(map(int, input().rstrip().split()))

        result = gridWalking(m, x, D)

        fptr.write(str(result) + '\n')

    fptr.close()
