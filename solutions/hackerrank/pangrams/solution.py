#!/bin/python3
import os, string

def pangrams(s):
    return "pangram" if set(string.ascii_lowercase)<=set(s.lower()) else "not pangram"

if __name__ == "__main__":
    fptr=open(os.environ["OUTPUT_PATH"], "w"); s=input()
    fptr.write(pangrams(s)+chr(10)); fptr.close()
