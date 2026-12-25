import math
import os
import random
import re
import sys

def xoringNinja(arr):
    MOD = 10**9 + 7
    # OR sum of all elements in arr
    or_sum = 0
    for x in arr:
        or_sum |= x

    # Total subsets = 2^n. Each element appears in 2^(n-1) subsets.
    # For a bit position that is set in or_sum, exactly half of the subsets (i.e., 2^(n-1))
    # will have an odd number of elements containing this bit, hence the bit contributes
    # (1 << bit) * 2^(n-1) to each subset XOR, summed over all subsets.
    # Total sum for all bits = (OR sum) * 2^(n-1)

    n = len(arr)
    power_val = pow(2, n - 1, MOD)

    ans = (or_sum * power_val) % MOD
    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        arr_count = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = xoringNinja(arr)

        fptr.write(str(result) + '\n')

    fptr.close()
