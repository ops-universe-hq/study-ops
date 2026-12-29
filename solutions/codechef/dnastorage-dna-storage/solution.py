for _ in range(int(input())):
    input()
    s=input().strip()
    print("".join("ATCG"[int(s[i:i+2],2)] for i in range(0,len(s),2)))
