from collections import defaultdict, deque

class Solution:
    def findSequences(self, words, s, e):
        word_set = set(words)
        if e not in word_set:
            return []

        distance = {s: 0}
        parents = defaultdict(list)
        queue = deque([s])
        target_distance = None
        alphabet = 'abcdefghijklmnopqrstuvwxyz'

        while queue:
            word = queue.popleft()
            depth = distance[word]
            if target_distance is not None and depth >= target_distance:
                continue
            chars = list(word)
            for i, original in enumerate(chars):
                for ch in alphabet:
                    if ch == original:
                        continue
                    chars[i] = ch
                    neighbor = ''.join(chars)
                    if neighbor in word_set:
                        next_depth = depth + 1
                        if neighbor not in distance:
                            distance[neighbor] = next_depth
                            parents[neighbor].append(word)
                            queue.append(neighbor)
                        elif distance[neighbor] == next_depth:
                            parents[neighbor].append(word)
                        if neighbor == e:
                            target_distance = next_depth
                chars[i] = original

        if e not in distance:
            return []

        result = []
        path = [e]
        def build(word):
            if word == s:
                result.append(path[::-1])
                return
            for previous in parents[word]:
                path.append(previous)
                build(previous)
                path.pop()
        build(e)
        return result
