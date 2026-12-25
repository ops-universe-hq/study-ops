class Solution:
    def search(self, pat: str, txt: str) -> int:
        k = len(pat)
        n = len(txt)

        if k > n:
            return 0

        pat_count = [0] * 26
        txt_count = [0] * 26

        for i in range(k):
            pat_count[ord(pat[i]) - ord('a')] += 1
            txt_count[ord(txt[i]) - ord('a')] += 1

        ans = 0
        if pat_count == txt_count:
            ans += 1

        for i in range(k, n):
            txt_count[ord(txt[i]) - ord('a')] += 1
            txt_count[ord(txt[i - k]) - ord('a')] -= 1

            if pat_count == txt_count:
                ans += 1

        return ans
