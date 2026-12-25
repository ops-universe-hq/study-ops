def minimumBribes(q):
    bribes = 0
    for index, person in enumerate(q):
        if person - (index + 1) > 2:
            return 'Too chaotic'
        for earlier in range(max(0, person - 2), index):
            if q[earlier] > person:
                bribes += 1
    return str(bribes)

if __name__ == '__main__':
    import os
    t = int(input().strip())
    answers = []
    for _ in range(t):
        n = int(input().strip())
        q = list(map(int, input().rstrip().split()))
        answers.append(minimumBribes(q))
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write('\n'.join(answers) + '\n')
