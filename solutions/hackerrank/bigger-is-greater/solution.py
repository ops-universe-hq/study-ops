import sys

def biggerIsGreater(w):
    chars = list(w)
    pivot = len(chars) - 2
    while pivot >= 0 and chars[pivot] >= chars[pivot + 1]:
        pivot -= 1
    if pivot < 0:
        return "no answer"
    successor = len(chars) - 1
    while chars[successor] <= chars[pivot]:
        successor -= 1
    chars[pivot], chars[successor] = chars[successor], chars[pivot]
    chars[pivot + 1:] = reversed(chars[pivot + 1:])
    return "".join(chars)

data = sys.stdin.buffer.read().decode().split()
t = int(data[0])
print("\n".join(biggerIsGreater(word) for word in data[1:t + 1]))
