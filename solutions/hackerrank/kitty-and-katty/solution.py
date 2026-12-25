#!/bin/python3

import math
import os
import random
import re
import sys

def solve():
    T = int(input().strip())

    for T_itr in range(T):
        n = int(input().strip())
        if n == 1:
            print("Kitty")
        else:
            if n % 2 == 1:
                print("Katty")
            else:
                print("Kitty")

if __name__ == '__main__':
    solve()
