import math
import os
import random
import re
import sys

def powersGame(n):
    if n % 8 == 0:
        return "Second"
    else:
        return "First"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        result = powersGame(n)

        fptr.write(result + '\n')

    fptr.close()
