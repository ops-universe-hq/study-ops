class Solution:
	def maxProduct(self, arr):
		if not arr:
			return 0

		max_so_far = arr[0]
		min_so_far = arr[0]
		result = arr[0]

		for i in range(1, len(arr)):
			curr = arr[i]
			temp_max = max(curr, max_so_far * curr, min_so_far * curr)
			min_so_far = min(curr, max_so_far * curr, min_so_far * curr)

			max_so_far = temp_max

			result = max(result, max_so_far)

		return result
