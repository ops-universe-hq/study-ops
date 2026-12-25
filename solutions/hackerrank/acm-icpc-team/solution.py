import math
import os
import random
import re
import sys

def acmTeam(topic):
    n = len(topic)
    m = len(topic[0])

    # Convert binary strings to integers for fast bitwise operations
    int_topics = [int(t, 2) for t in topic]

    max_topics = 0
    team_count = 0

    for i in range(n):
        for j in range(i + 1, n):
            # Bitwise OR to combine topics, then count the number of set bits
            combined = int_topics[i] | int_topics[j]
            # bin(x).count('1') is fast in Python
            topics_known = bin(combined).count('1')

            if topics_known > max_topics:
                max_topics = topics_known
                team_count = 1
            elif topics_known == max_topics:
                team_count += 1

    return [max_topics, team_count]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    topic = []

    for _ in range(n):
        topic_item = input()
        topic.append(topic_item)

    result = acmTeam(topic)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
