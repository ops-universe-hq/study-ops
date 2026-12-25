def almostSorted(arr):
    n = len(arr)
    left = 0
    while left + 1 < n and arr[left] < arr[left + 1]:
        left += 1

    if left == n - 1:
        print("yes")
        return

    right = n - 1
    while right > 0 and arr[right - 1] < arr[right]:
        right -= 1

    swapped = arr[:]
    swapped[left], swapped[right] = swapped[right], swapped[left]
    if all(swapped[i] < swapped[i + 1] for i in range(n - 1)):
        print("yes")
        print(f"swap {left + 1} {right + 1}")
        return

    reversed_segment = arr[:left] + arr[left:right + 1][::-1] + arr[right + 1:]
    if all(reversed_segment[i] < reversed_segment[i + 1] for i in range(n - 1)):
        print("yes")
        print(f"reverse {left + 1} {right + 1}")
        return

    print("no")


if __name__ == "__main__":
    n = int(input().strip())
    arr = list(map(int, input().split()))
    almostSorted(arr)
