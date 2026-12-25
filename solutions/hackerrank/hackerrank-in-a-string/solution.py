#!/bin/python3
import os

def hackerrankInString(s):
    target="hackerrank"; i=0
    for ch in s:
        if i<len(target) and ch==target[i]: i+=1
    return "YES" if i==len(target) else "NO"

if __name__ == "__main__":
    fptr=open(os.environ["OUTPUT_PATH"], "w"); q=int(input().strip())
    answers=[hackerrankInString(input()) for _ in range(q)]
    fptr.write(chr(10).join(answers)+chr(10)); fptr.close()
