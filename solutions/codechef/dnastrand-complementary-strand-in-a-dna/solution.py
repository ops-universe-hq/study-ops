for _ in range(int(input())):
    input()
    s=input().strip()
    print(s.translate(str.maketrans("ATCG","TAGC")))
