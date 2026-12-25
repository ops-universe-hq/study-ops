class Solution:
    def countPalindromePaths(self, parent, s):
        children = [[] for _ in parent]
        for i in range(1,len(s)):
            children[parent[i]].append(i)
        stack = [(0,0)]
        seen = {}
        bits = [1<<i for i in range(26)]
        ans = 0
        while stack:
            u, mask = stack.pop()
            ans += seen.get(mask,0)
            for b in bits:
                ans += seen.get(mask ^ b,0)
            seen[mask] = seen.get(mask,0)+1
            for v in children[u]:
                stack.append((v,mask ^ bits[ord(s[v])-97]))
        return ans
