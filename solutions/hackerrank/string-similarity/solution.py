import sys


def similarity(text):
    n = len(text)
    z = [0] * n
    left = right = 0
    total = n
    for i in range(1, n):
        if i <= right:
            z[i] = min(right - i + 1, z[i - left])
        while i + z[i] < n and text[z[i]] == text[i + z[i]]:
            z[i] += 1
        total += z[i]
        if i + z[i] - 1 > right:
            left, right = i, i + z[i] - 1
    return total


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    count = int(data[0])
    print("\n".join(str(similarity(text.decode())) for text in data[1:1 + count]))


if __name__ == "__main__":
    main()
