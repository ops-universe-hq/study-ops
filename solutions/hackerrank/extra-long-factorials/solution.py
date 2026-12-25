import os


def extraLongFactorials(n):
    result = 1
    for factor in range(2, n + 1):
        result *= factor
    print(result)


if __name__ == "__main__":
    extraLongFactorials(int(input().strip()))
