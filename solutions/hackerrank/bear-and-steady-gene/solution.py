from collections import Counter

def steadyGene(gene):
    n = len(gene)
    target = n // 4
    counts = Counter(gene)
    if all(counts[ch] <= target for ch in 'ACGT'):
        return 0
    left = 0
    best = n
    for right, ch in enumerate(gene):
        counts[ch] -= 1
        while left <= right and all(counts[x] <= target for x in 'ACGT'):
            best = min(best, right - left + 1)
            counts[gene[left]] += 1
            left += 1
    return best
