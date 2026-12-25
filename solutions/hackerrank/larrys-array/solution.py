def larrysArray(values):
    size = len(values)
    tree = [0] * (size + 1)
    inversions = 0
    seen = 0
    for value in values:
        index = value
        prefix_count = 0
        while index > 0:
            prefix_count += tree[index]
            index -= index & -index
        inversions += seen - prefix_count
        index = value
        while index <= size:
            tree[index] += 1
            index += index & -index
        seen += 1
    return "YES" if inversions % 2 == 0 else "NO"


def solve(data):
    numbers = list(map(int, data.split()))
    tests = numbers[0]
    pos = 1
    answers = []
    for _ in range(tests):
        length = numbers[pos]
        pos += 1
        values = numbers[pos:pos + length]
        pos += length
        answers.append(larrysArray(values))
    return "\n".join(answers)

if __name__ == '__main__':
    import sys
    print(solve(sys.stdin.buffer.read().decode()))
