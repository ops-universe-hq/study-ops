class Solution:
    def countRevPairs(self, arr):
        def merge_sort(arr, temp, left, right):
            if left >= right:
                return 0

            mid = (left + right) // 2
            count = merge_sort(arr, temp, left, mid) + merge_sort(arr, temp, mid + 1, right)

            j = mid + 1
            for i in range(left, mid + 1):
                while j <= right and arr[i] > 2 * arr[j]:
                    j += 1
                count += (j - (mid + 1))

            # Merge step
            i = left
            j = mid + 1
            k = left
            while i <= mid and j <= right:
                if arr[i] <= arr[j]:
                    temp[k] = arr[i]
                    i += 1
                else:
                    temp[k] = arr[j]
                    j += 1
                k += 1

            while i <= mid:
                temp[k] = arr[i]
                i += 1
                k += 1

            while j <= right:
                temp[k] = arr[j]
                j += 1
                k += 1

            for i in range(left, right + 1):
                arr[i] = temp[i]

            return count

        temp = [0] * len(arr)
        return merge_sort(arr, temp, 0, len(arr) - 1)
