def pairs(k, arr):
    values = set(arr)
    return sum(value + k in values for value in values)

if __name__ == '__main__':
    import os
    n, k = map(int, input().rstrip().split())
    arr = list(map(int, input().rstrip().split()))
    result = pairs(k, arr)
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(result) + '\n')
