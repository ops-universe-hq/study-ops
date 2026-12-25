#!/bin/python3
import os

def marsExploration(s):
    return sum(ch != "SOS"[i%3] for i,ch in enumerate(s))

if __name__ == "__main__":
    fptr=open(os.environ["OUTPUT_PATH"], "w"); s=input()
    fptr.write(str(marsExploration(s))+chr(10)); fptr.close()
