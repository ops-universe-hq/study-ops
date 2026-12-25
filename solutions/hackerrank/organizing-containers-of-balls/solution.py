import sys

def organizingContainers(container):
    container_totals = sorted(sum(row) for row in container)
    type_totals = sorted(map(sum, zip(*container)))
    return "Possible" if container_totals == type_totals else "Impossible"

data = list(map(int, sys.stdin.buffer.read().split()))
queries = data[0]
pos = 1
answers = []
for _ in range(queries):
    n = data[pos]
    pos += 1
    matrix = []
    for _ in range(n):
        matrix.append(data[pos:pos + n])
        pos += n
    answers.append(organizingContainers(matrix))
print("\n".join(answers))
