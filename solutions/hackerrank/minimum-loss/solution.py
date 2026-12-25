import os

def minimumLoss(price):
    ordered = sorted((value, year) for year, value in enumerate(price))
    best = float("inf")
    for (lower, sell_year), (higher, buy_year) in zip(ordered, ordered[1:]):
        if buy_year < sell_year:
            best = min(best, higher - lower)
    return best

if __name__ == "__main__":
    n = int(input().strip())
    price = list(map(int, input().split()))
    with open(os.environ["OUTPUT_PATH"], "w") as fptr:
        fptr.write(str(minimumLoss(price)) + "\n")
