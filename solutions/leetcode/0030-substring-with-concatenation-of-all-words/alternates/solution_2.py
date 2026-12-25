from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        if not words:
            return []
        width = len(words[0])
        needed = len(words)
        required = Counter(words)
        answer = []
        for offset in range(width):
            left = offset
            seen = Counter()
            matched = 0
            for right in range(offset, len(s) - width + 1, width):
                word = s[right:right + width]
                if word not in required:
                    seen.clear()
                    matched = 0
                    left = right + width
                    continue
                seen[word] += 1
                matched += 1
                while seen[word] > required[word]:
                    old = s[left:left + width]
                    seen[old] -= 1
                    matched -= 1
                    left += width
                if matched == needed:
                    answer.append(left)
                    old = s[left:left + width]
                    seen[old] -= 1
                    matched -= 1
                    left += width
        return answer
