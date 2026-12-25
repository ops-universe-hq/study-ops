import os

def catAndMouse(x, y, z):
    a, b = abs(x - z), abs(y - z)
    if a < b:
        return "Cat A"
    if b < a:
        return "Cat B"
    return "Mouse C"

if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")
    q = int(input().strip())
    for _ in range(q):
        x, y, z = map(int, input().split())
        fptr.write(catAndMouse(x, y, z) + "\n")
    fptr.close()
