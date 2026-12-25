from collections import Counter
import os

def isValid(s):
    frequencies = Counter(Counter(s).values())
    if len(frequencies) <= 1:
        return "YES"
    if len(frequencies) != 2:
        return "NO"
    (low, low_count), (high, high_count) = sorted(frequencies.items())
    if low == 1 and low_count == 1:
        return "YES"
    if high == low + 1 and high_count == 1:
        return "YES"
    return "NO"

if __name__ == "__main__":
    s = input().strip()
    with open(os.environ["OUTPUT_PATH"], "w") as fptr:
        fptr.write(isValid(s) + "\n")
