import heapq

class Solution:
    def findOrder(self, words):
        letters = set(''.join(words))
        graph = {ch: set() for ch in letters}
        indegree = {ch: 0 for ch in letters}
        for first, second in zip(words, words[1:]):
            limit = min(len(first), len(second))
            for i in range(limit):
                if first[i] != second[i]:
                    if second[i] not in graph[first[i]]:
                        graph[first[i]].add(second[i])
                        indegree[second[i]] += 1
                    break
            else:
                if len(first) > len(second):
                    return ""
        ready = [ch for ch in letters if indegree[ch] == 0]
        heapq.heapify(ready)
        order = []
        while ready:
            ch = heapq.heappop(ready)
            order.append(ch)
            for nxt in graph[ch]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    heapq.heappush(ready, nxt)
        return ''.join(order) if len(order) == len(letters) else ""
