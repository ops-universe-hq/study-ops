class Solution:
    def maxPrimeSubset(self, n: int, s: int) -> list[int]:
        def is_prime(x):
            if x < 2:
                return False
            for i in range(2, int(x**0.5) + 1):
                if x % i == 0:
                    return False
            return True

        primes = [i for i in range(2, n + 1) if is_prime(i)]
        m = len(primes)

        # DP state: dp[sum] = (min_count, -lex_val_or_identifier) or similar.
        # Since we want:
        # 1. Max sum
        # 2. Min count
        # 3. Lexicographically smallest
        # We can search backwards from primes, or just use DP.
        # But $n, s \le 1000$, standard DP storing the best representation might be a bit heavy for lex order,
        # however, since $s \le 1000$, we can store for each sum: (count, subset_list)
        # Wait, Python can handle lists, but total states = 1001.
        # Let's refine the DP state for each sum up to s:
        # dp[w] = (count, subset)
        # To optimize comparison:
        # Better: Since we process primes in increasing order,
        # when we transition, we append the prime.
        # Wait, if we process primes from largest to smallest, the subset naturally builds in reverse,
        # or if we process from smallest to largest, we can carefully update.
        # Actually, let's just use standard DP where dp[w] stores (count, list_of_primes).
        # But we need lexicographically smallest. If we process primes from smallest to largest:
        # If we include a prime, it goes to the end. That doesn't naturally keep lex order easy unless we compare full lists.
        # Alternatively, process primes from LARGEST to SMALLEST.
        # If we consider primes in descending order: [p_k, p_{k-1}, ..., p_1]
        # When we include p, it is smaller than all previously included primes, so it should be at the FRONT.
        # Thus, if we build from largest to smallest, including a prime prepends it.
        # Prepending smaller elements naturally maintains lexicographical order!
        # Let's check:
        # Suppose available primes (descending): 13, 11, 7, 5, 3, 2.
        # We want sum = 18.
        # If we process 13, 11, 7, 5, 3, 2:
        # For each prime, we can either include it (prepend to subset) or skip.

        primes.sort(reverse=True)

        # dp[w] = tuple: (count, list_of_primes)
        # Initialize: dp[0] = (0, [])
        # All other dp[w] = (inf, [])

        import math
        dp = [None] * (s + 1)
        dp[0] = (0, [])

        for p in primes:
            for w in range(s, p - 1, -1):
                prev = dp[w - p]
                if prev is not None:
                    cnt, lst = prev
                    new_cnt = cnt + 1
                    # Since we iterate primes in descending order, 'p' is smaller
                    # than any prime currently in 'lst' (because 'lst' was formed by
                    # even larger primes processed earlier).
                    # Wait! If we process descending: 13, then 11, then 7...
                    # When we are at 7, the elements in 'lst' are from {13, 11}.
                    # So 7 is SMALLER than 13 and 11.
                    # If we prepend 7, the list becomes [7, 13, 11] which is NOT sorted!
                    # Ah, we want the final list to be in INCREASING order.
                    # If we want final list in increasing order,
                    # and we process primes in DESCENDING order:
                    # When we include 7, it is smaller than 13 and 11, so it should go at the BEGINNING.
                    # Wait, if the final list must be increasing, e.g., [5, 13],
                    # 5 comes before 13.
                    # If we process descending: 13 then 5.
                    # First we take 13 -> [13]. Then we take 5 -> 5 is smaller than 13, so 5 goes BEFORE 13 -> [5, 13].
                    # Yes! Prepending a smaller element to a sorted descending/ascending list?
                    # Wait. If existing is [13], and we prepend 5, we get [5, 13], which is increasing!
                    # Let's trace:
                    # Primes descending: 13, 11, 7, 5, 3, 2.
                    # Target sum 18.
                    # Subsets with sum 18: [5, 13] and [7, 11].
                    # Let's see how [5, 13] is formed:
                    # Process 13: take 13 -> [13] (sum 13)
                    # Process 11: ...
                    # Process 7: ...
                    # Process 5: take 5, add to [13] -> prepend 5 to [13] -> [5, 13] (sum 18).
                    # Is [5, 13] increasing? Yes, 5 < 13.
                    # What about [7, 11]?
                    # Process 11: take 11 -> [11] (sum 11)
                    # Process 7: take 7, prepend to [11] -> [7, 11] (sum 18).
                    # Is [7, 11] increasing? Yes, 7 < 11.
                    # So processing primes in DESCENDING order and PREPENDING the prime
                    # actually results in an INCREASING order list!
                    # Let's double check:
                    # Suppose we take 13, then 11. Descending: 13, then 11.
                    # 13 first: [13]
                    # Then 11: 11 < 13, prepend 11 -> [11, 13].
                    # Is [11, 13] increasing? Yes! Because 11 < 13, and 13 was alone, so [11, 13] is increasing.
                    # What if we had [13, 11]? That would be decreasing. But we prepended, so 11 is before 13 -> [11, 13].
                    # So prepending when processing descending ALWAYS keeps the list sorted in increasing order!

                    new_lst = [p] + lst
                    candidate = (new_cnt, new_lst)

                    if dp[w] is None:
                        dp[w] = candidate
                    else:
                        # Compare candidate and dp[w]
                        # Criteria:
                        # 1. Max sum -> we are at fixed w, so sum is same.
                        # 2. Min count -> smaller new_cnt is better.
                        # 3. Lexicographically smallest -> smaller list elements first.
                        curr_cnt, curr_lst = dp[w]
                        if new_cnt < curr_cnt:
                            dp[w] = candidate
                        elif new_cnt == curr_cnt:
                            if new_lst < curr_lst:
                                dp[w] = candidate

        # Now we need to find the maximum sum <= s that has a valid subset.
        best_w = -1
        best_val = None

        for w in range(s, -1, -1):
            if dp[w] is not None:
                best_w = w
                best_val = dp[w]
                break

        if best_w <= 0 or best_val is None:
            return []

        return best_val[1]
