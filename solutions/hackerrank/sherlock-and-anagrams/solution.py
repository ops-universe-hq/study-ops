from collections import Counter
def sherlockAndAnagrams(s):
    counts = Counter()
    for i in range(len(s)):
        freq = [0] * 26
        for j in range(i, len(s)):
            freq[ord(s[j]) - 97] += 1
            counts[tuple(freq)] += 1
    return sum(v * (v - 1) // 2 for v in counts.values())
if __name__ == '__main__':
    q = int(input().strip())
    with open(__import__('os').environ['OUTPUT_PATH'], 'w') as fptr:
        for _ in range(q):
            fptr.write(str(sherlockAndAnagrams(input().strip())) + '\n')
