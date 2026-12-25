WORDS = {
    0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
    6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
    11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen",
    15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen",
    19: "nineteen", 20: "twenty", 21: "twenty one", 22: "twenty two",
    23: "twenty three", 24: "twenty four", 25: "twenty five",
    26: "twenty six", 27: "twenty seven", 28: "twenty eight",
    29: "twenty nine", 30: "thirty",
}

def timeInWords(h, m):
    if m == 0:
        return f"{WORDS[h]} o' clock"
    if m == 15:
        return f"quarter past {WORDS[h]}"
    if m == 30:
        return f"half past {WORDS[h]}"
    if m < 30:
        unit = "minute" if m == 1 else "minutes"
        return f"{WORDS[m]} {unit} past {WORDS[h]}"
    remaining = 60 - m
    next_hour = h % 12 + 1
    if remaining == 15:
        return f"quarter to {WORDS[next_hour]}"
    unit = "minute" if remaining == 1 else "minutes"
    return f"{WORDS[remaining]} {unit} to {WORDS[next_hour]}"

if __name__ == "__main__":
    import os
    h = int(input().strip())
    m = int(input().strip())
    with open(os.environ["OUTPUT_PATH"], "w") as fptr:
        fptr.write(timeInWords(h, m) + "\n")
