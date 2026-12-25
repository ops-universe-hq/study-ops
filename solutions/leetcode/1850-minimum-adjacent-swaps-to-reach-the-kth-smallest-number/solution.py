class Solution:
    def getMinSwaps(self, num: str, k: int) -> int:
        # Helper function to find the next permutation
        def next_permutation(arr):
            i = len(arr) - 2
            while i >= 0 and arr[i] >= arr[i + 1]:
                i -= 1
            if i >= 0:
                j = len(arr) - 1
                while arr[j] <= arr[i]:
                    j -= 1
                arr[i], arr[j] = arr[j], arr[i]
            arr[i + 1:] = reversed(arr[i + 1:])
            return arr

        # Step 1: Find the k-th smallest wonderful integer
        original = list(num)
        target = list(num)
        for _ in range(k):
            target = next_permutation(target)

        # Step 2: Calculate minimum adjacent swaps to transform original to target
        n = len(original)
        swaps = 0
        orig_list = list(original)
        target_list = list(target)

        for i in range(n):
            if orig_list[i] != target_list[i]:
                # Find the first occurrence of target_list[i] in orig_list from i
                j = i
                while orig_list[j] != target_list[i]:
                    j += 1
                # Shift elements to the right to bring orig_list[j] to position i
                while j > i:
                    orig_list[j], orig_list[j - 1] = orig_list[j - 1], orig_list[j]
                    j -= 1
                    swaps += 1

        return swaps
