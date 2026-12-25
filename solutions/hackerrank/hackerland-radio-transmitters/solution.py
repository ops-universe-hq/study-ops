def hackerlandRadioTransmitters(x, k):
    houses = sorted(x)
    transmitters = 0
    i = 0
    while i < len(houses):
        transmitters += 1
        leftmost = houses[i]
        while i < len(houses) and houses[i] <= leftmost + k:
            i += 1
        transmitter = houses[i - 1]
        while i < len(houses) and houses[i] <= transmitter + k:
            i += 1
    return transmitters

if __name__ == '__main__':
    n, k = map(int, input().split())
    x = list(map(int, input().split()))
    print(hackerlandRadioTransmitters(x, k))
