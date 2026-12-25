def countSort(arr):
    if not arr:
        print("")
        return
    buckets = [[] for _ in range(max(int(x) for x, _ in arr) + 1)]
    midpoint = len(arr) // 2
    for i, (raw_key, value) in enumerate(arr):
        key = int(raw_key)
        buckets[key].append("-" if i < midpoint else value)
    print(" ".join(value for bucket in buckets for value in bucket))
