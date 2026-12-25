import math
import os


def encryption(s):
    text = s.replace(" ", "")
    length = len(text)
    rows = math.floor(math.sqrt(length))
    columns = math.ceil(math.sqrt(length))
    if rows * columns < length:
        rows += 1
    return " ".join(text[column::columns] for column in range(columns))


if __name__ == "__main__":
    result = encryption(input().rstrip("\n"))
    with open(os.environ.get("OUTPUT_PATH", "/dev/stdout"), "w") as output:
        output.write(result + "\n")
