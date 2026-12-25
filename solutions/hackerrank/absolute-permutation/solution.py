import os


def absolutePermutation(n, k):
    if k == 0:
        return list(range(1, n + 1))
    if n % (2 * k):
        return [-1]
    return [i + (k if ((i - 1) // k) % 2 == 0 else -k) for i in range(1, n + 1)]


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    t = int(input().strip())
    for _ in range(t):
        n, k = map(int, input().rstrip().split())
        result = absolutePermutation(n, k)
        fptr.write(' '.join(map(str, result)) + '\n')
    fptr.close()
