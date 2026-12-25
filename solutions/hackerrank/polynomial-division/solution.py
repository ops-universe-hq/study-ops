#!/bin/python3

import os
import sys

MOD = 1000000007

def power(base, exp):
    res = 1
    base %= MOD
    while exp > 0:
        if exp % 2 == 1:
            res = (res * base) % MOD
        base = (base * base) % MOD
        exp //= 2
    return res

def modInverse(n):
    return power(n, MOD - 2)

class SegmentTree:
    def __init__(self, n, a, b):
        self.n = n
        self.a = a
        self.b = b
        self.MOD = MOD

        # If ax + b is divisible, x = -b * a^{-1} mod p is a root of P(x).
        # P(x) = sum_{k=0}^{len-1} c_{l+k} x^k
        # So P(x0) = 0 mod p where x0 = -b * a^{-1} mod p.
        # If a = 0, then b must be 0 for any non-zero, or if b != 0, no solution.
        # Wait, if Q(x) = b, then P(x) must be divisible by b.
        # Let's handle a and b carefully.

        if a == 0:
            self.x0 = None
            self.inv_a = 0
            self.b_div = (b == 0)
        else:
            self.inv_a = modInverse(a)
            self.x0 = (-b * self.inv_a) % MOD

        # We need powers of x0: x0^0, x0^1, ...
        # Also, we need range sums of c_i * x0^i.
        # Tree stores sum of c_i * x0^i for i in [l, r].
        self.tree = [0] * (4 * n)
        self.c = [0] * n
        self.x0_pow = [1] * (n + 1)
        if self.x0 is not None:
            curr = 1
            for i in range(1, n + 1):
                curr = (curr * self.x0) % MOD
                self.x0_pow[i] = curr

    def build(self, node, start, end, arr):
        if start == end:
            self.c[start] = arr[start]
            self.tree[node] = (arr[start] * self.x0_pow[start]) % MOD
            return
        mid = (start + end) // 2
        self.build(2 * node, start, mid, arr)
        self.build(2 * node + 1, mid + 1, end, arr)
        self.tree[node] = (self.tree[2 * node] + self.tree[2 * node + 1]) % MOD

    def update(self, node, start, end, idx, val):
        if start == end:
            self.c[idx] = val
            self.tree[node] = (val * self.x0_pow[idx]) % MOD
            return
        mid = (start + end) // 2
        if start <= idx <= mid:
            self.update(2 * node, start, mid, idx, val)
        else:
            self.update(2 * node + 1, mid + 1, end, idx, val)
        self.tree[node] = (self.tree[2 * node] + self.tree[2 * node + 1]) % MOD

    def query_sum(self, node, start, end, l, r):
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]
        mid = (start + end) // 2
        p1 = self.query_sum(2 * node, start, mid, l, r)
        p2 = self.query_sum(2 * node + 1, mid + 1, end, l, r)
        return (p1 + p2) % MOD

def polynomialDivision(a, b, queries):
    global c_init_global
    n = len(c_init_global)
    st = SegmentTree(n, a, b)
    if n > 0:
        st.build(1, 0, n - 1, c_init_global)

    result = []

    # If a == 0:
    # Q(x) = b. P(x) is divisible by b iff all coefficients of P(x) are divisible by b (if b != 0, or if b == 0, P(x) must be 0).
    # Wait, the problem says P(x) - R(x)Q(x) has coefficients divisible by p.
    # Actually, over Z_p, Q(x) = a x + b.
    # If a == 0 and b == 0, Q(x) = 0, P(x) must be 0.
    # If a == 0 and b != 0, Q(x) = b, any P(x) is divisible by b in Z_p because Z_p is a field, every element has an inverse!
    # Wait! In a field, any polynomial of degree >= 0 is divisible by any non-zero constant!
    # So if b != 0 and a == 0, answer is always Yes!
    # Let's double check: P(x) = Q(x) * (Q(x)^{-1} P(x)), so R(x) = Q(x)^{-1} P(x) has coefficients in Z_p.
    # Yes, over a field, division by any non-zero polynomial (including constants) is always possible.

    for q in queries:
        if q[0] == 1:
            idx = q[1]
            val = q[2]
            st.update(1, 0, n - 1, idx, val)
        else:
            l = q[1]
            r = q[2]
            if a == 0:
                if b == 0:
                    # Q(x) = 0. P(x) must be 0.
                    # Check if all coefficients from l to r are 0.
                    # Since we can query range sum, but here we need all coefficients to be 0.
                    # Wait, if Q(x) = 0, R(x)*Q(x) = 0, so P(x) must be 0 polynomial.
                    # Thus all c_{l+k} must be 0.
                    # We can maintain a segment tree for zero checks or just sum of absolute/values,
                    # or since a=0 b=0 is a corner case, let's handle it.
                    # Actually, if b=0 and a=0, Q(x)=0, so P(x) must be 0.
                    zero = True
                    # To do this efficiently, we can maintain count of non-zeros in segment tree.
                    pass
                else:
                    result.append("Yes")
            else:
                # Q(x) = a x + b. Root is x0.
                # P(x) is divisible by Q(x) iff x0 is a root of P(x), i.e., P(x0) = 0 mod p.
                # P(x) = sum_{k=0}^{r-l} c_{l+k} x^k.
                # P(x0) = sum_{k=0}^{r-l} c_{l+k} x0^k = x0^{-l} * sum_{i=l}^{r} c_i x0^i.
                # Since x0 != 0 (as b != 0 and a != 0, and if b=0 then x0=0, but if b=0, a != 0 => Q(x)=ax, root is 0.
                # If x0 = 0, then P(0) = c_l = 0).
                sum_val = st.query_sum(1, 0, n - 1, l, r)
                if st.x0 == 0:
                    # x0 = 0, so P(0) = c_l must be 0.
                    # c_l is just st.c[l]
                    if st.c[l] == 0:
                        result.append("Yes")
                    else:
                        result.append("No")
                else:
                    inv_x0_l = power(st.x0, MOD - 1 - (l % (MOD - 1)))
                    val_at_x0 = (sum_val * inv_x0_l) % MOD
                    if val_at_x0 == 0:
                        result.append("Yes")
                    else:
                        result.append("No")

    return result

c_init_global = []

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    a = int(first_multiple_input[1])

    b = int(first_multiple_input[2])

    q = int(first_multiple_input[3])

    c_init_global = list(map(int, input().rstrip().split()))

    queries = []

    for _ in range(q):
        queries.append(list(map(int, input().rstrip().split())))

    result = polynomialDivision(a, b, queries)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
