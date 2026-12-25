import os
from collections import Counter

def pickingNumbers(a):
    counts = Counter(a)
    return max((counts[x] + counts[x + 1] for x in counts), default=0)

if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    n = int(input().strip())
    a = list(map(int, input().rstrip().split()))
    fptr.write(str(pickingNumbers(a)) + "\n")
    fptr.close()
