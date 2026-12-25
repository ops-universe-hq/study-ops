class Solution:
	def lowerArray(self, arr):
		def merge_sort(enum_arr):
			if len(enum_arr) <= 1:
				return enum_arr

			mid = len(enum_arr) // 2
			left = merge_sort(enum_arr[:mid])
			right = merge_sort(enum_arr[mid:])

			merged = []
			i = j = 0
			right_smaller_count = 0

			while i < len(left) and j < len(right):
				if left[i][1] > right[j][1]:
					right_smaller_count += 1
					merged.append(right[j])
					j += 1
				else:
					res[left[i][0]] += right_smaller_count
					merged.append(left[i])
					i += 1

			while i < len(left):
				res[left[i][0]] += right_smaller_count
				merged.append(left[i])
				i += 1

			while j < len(right):
				merged.append(right[j])
				j += 1

			return merged

		n = len(arr)
		res = [0] * n
		enum_arr = list(enumerate(arr))
		merge_sort(enum_arr)
		return res
