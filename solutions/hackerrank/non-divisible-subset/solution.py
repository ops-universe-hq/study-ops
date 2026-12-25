def nonDivisibleSubset(k, s):
    remainders = [0] * k
    for value in s:
        remainders[value % k] += 1

    size = min(remainders[0], 1)
    for remainder in range(1, (k + 1) // 2):
        size += max(remainders[remainder], remainders[k - remainder])
    if k % 2 == 0:
        size += min(remainders[k // 2], 1)
    return size


if __name__ == "__main__":
    n, k = map(int, input().split())
    s = list(map(int, input().split()))
    print(nonDivisibleSubset(k, s))
