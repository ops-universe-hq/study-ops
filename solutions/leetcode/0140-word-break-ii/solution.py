from functools import lru_cache
class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        words = set(wordDict)
        lengths = sorted({len(w) for w in words})
        @lru_cache(None)
        def build(i):
            if i == len(s):
                return ['']
            result = []
            for length in lengths:
                word = s[i:i + length]
                if word in words:
                    for tail in build(i + length):
                        result.append(word + (' ' + tail if tail else ''))
            return result
        return build(0)
