#!/bin/python3
import os

def minimumNumber(n, password):
    groups=("0123456789", "abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "!@#$%^&*()-+")
    missing=sum(not any(ch in group for ch in password) for group in groups)
    return max(missing, 6-n)

if __name__ == "__main__":
    fptr=open(os.environ["OUTPUT_PATH"], "w")
    n=int(input().strip()); password=input()
    fptr.write(str(minimumNumber(n, password))+chr(10)); fptr.close()
