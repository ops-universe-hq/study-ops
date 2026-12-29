class Solution:
    def countPairs(self, nums):
        from collections import Counter
        seen = Counter()
        total = 0
        for x in sorted(nums):
            digits = list(str(x))
            options = {x}
            for i in range(len(digits)):
                for j in range(i):
                    digits[i],digits[j] = digits[j],digits[i]
                    options.add(int(''.join(digits)))
                    digits[i],digits[j] = digits[j],digits[i]
            total += sum(seen[v] for v in options)
            seen[x] += 1
        return total
