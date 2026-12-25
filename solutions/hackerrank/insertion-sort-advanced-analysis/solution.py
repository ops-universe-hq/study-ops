import sys


def insertionSort(arr):
    def sort_and_count(values):
        if len(values) < 2:
            return values, 0
        mid = len(values) // 2
        left, left_count = sort_and_count(values[:mid])
        right, right_count = sort_and_count(values[mid:])
        merged = []
        i = j = 0
        count = left_count + right_count
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                count += len(left) - i
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, count

    return sort_and_count(arr)[1]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    queries, pos = data[0], 1
    answers = []
    for _ in range(queries):
        n = data[pos]
        pos += 1
        arr = data[pos:pos + n]
        pos += n
        answers.append(str(insertionSort(arr)))
    print("\n".join(answers))


if __name__ == "__main__":
    main()
