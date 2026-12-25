from collections import defaultdict, deque

class Solution:
    def wordLadder(self, words, s, e):
        word_set = set(words)
        if e not in word_set:
            return 0
        if s == e:
            return 1

        length = len(s)
        buckets = defaultdict(list)
        for word in word_set:
            for i in range(length):
                buckets[word[:i] + '*' + word[i + 1:]].append(word)

        queue = deque([(s, 1)])
        visited = {s}
        while queue:
            word, steps = queue.popleft()
            for i in range(length):
                pattern = word[:i] + '*' + word[i + 1:]
                for neighbor in buckets[pattern]:
                    if neighbor == e:
                        return steps + 1
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, steps + 1))
                buckets[pattern].clear()
        return 0
