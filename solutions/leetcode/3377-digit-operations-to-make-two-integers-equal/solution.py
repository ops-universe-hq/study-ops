import heapq

class Solution:
    def minOperations(self, n: int, m: int) -> int:
        MAX_VAL = 10000
        is_prime = [True] * MAX_VAL
        is_prime[0] = is_prime[1] = False
        for i in range(2, int(MAX_VAL**0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, MAX_VAL, i):
                    is_prime[j] = False

        if is_prime[n] or is_prime[m]:
            return -1

        pq = [(n, n)]
        dist = {n: n}

        while pq:
            cost, curr = heapq.heappop(pq)

            if curr == m:
                return cost

            if cost > dist.get(curr, float('inf')):
                continue

            s_curr = str(curr)
            length = len(s_curr)

            for i in range(length):
                digit = int(s_curr[i])

                # Increase digit
                if digit < 9:
                    next_val = curr + (10**(length - 1 - i))
                    if not is_prime[next_val]:
                        new_cost = cost + next_val
                        if new_cost < dist.get(next_val, float('inf')):
                            dist[next_val] = new_cost
                            heapq.heappush(pq, (new_cost, next_val))

                # Decrease digit
                if digit > 0:
                    next_val = curr - (10**(length - 1 - i))
                    if not is_prime[next_val]:
                        new_cost = cost + next_val
                        if new_cost < dist.get(next_val, float('inf')):
                            dist[next_val] = new_cost
                            heapq.heappush(pq, (new_cost, next_val))

        return -1
