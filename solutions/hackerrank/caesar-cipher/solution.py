#!/bin/python3
import os

def caesarCipher(s, k):
    k %= 26
    out=[]
    for ch in s:
        if ch.islower(): out.append(chr((ord(ch)-97+k)%26+97))
        elif ch.isupper(): out.append(chr((ord(ch)-65+k)%26+65))
        else: out.append(ch)
    return "".join(out)

if __name__ == "__main__":
    fptr=open(os.environ["OUTPUT_PATH"], "w")
    n=int(input().strip()); s=input(); k=int(input().strip())
    fptr.write(caesarCipher(s,k)+chr(10)); fptr.close()
