import os

def getMoneySpent(keyboards, drives, b):
    return max((k + d for k in keyboards for d in drives if k + d <= b), default=-1)

if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    first_multiple_input = input().rstrip().split()
    b, n, m = map(int, first_multiple_input)
    keyboards = list(map(int, input().rstrip().split()))
    drives = list(map(int, input().rstrip().split()))
    moneySpent = getMoneySpent(keyboards, drives, b)
    fptr.write(str(moneySpent) + "\n")
    fptr.close()
