from collections import defaultdict

class Solution:
    def accMerge(self, arr):
        n = len(arr)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1

        owner = {}
        for i, account in enumerate(arr):
            for email in account[1:]:
                if email in owner:
                    union(i, owner[email])
                else:
                    owner[email] = i

        emails_by_root = defaultdict(list)
        for email, i in owner.items():
            emails_by_root[find(i)].append(email)

        merged = []
        for root, emails in emails_by_root.items():
            merged.append([arr[find(root)][0]] + sorted(emails))
        return merged
