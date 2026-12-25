import collections

class Solution:
    def networkBecomesIdle(self, edges: list[list[int]], patience: list[int]) -> int:
        n = len(patience)
        graph = collections.defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        # BFS to find the shortest distance from master (0) to all other servers
        dist = [-1] * n
        dist[0] = 0
        queue = collections.deque([0])

        while queue:
            curr = queue.popleft()
            for neighbor in graph[curr]:
                if dist[neighbor] == -1:
                    dist[neighbor] = dist[curr] + 1
                    queue.append(neighbor)

        max_idle_time = 0

        for i in range(1, n):
            round_trip_time = 2 * dist[i]
            p = patience[i]

            # The last message is sent at time `last_sent` before the first reply arrives.
            # Reply arrives at `round_trip_time`.
            # Resends happen at p, 2p, 3p, ... strictly less than round_trip_time.
            if round_trip_time % p == 0:
                last_sent = round_trip_time - p
            else:
                last_sent = (round_trip_time // p) * p

            # The last message arrives back at `last_sent + round_trip_time`
            last_arrival = last_sent + round_trip_time
            max_idle_time = max(max_idle_time, last_arrival)

        # Network becomes idle at 1 second after the very last message arrives
        return max_idle_time + 1
