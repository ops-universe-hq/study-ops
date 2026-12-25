class Solution:
	def bracketNumbers(self, s):
		stack = []
		result = []
		counter = 0

		for char in s:
			if char == '(':
				counter += 1
				stack.append(counter)
				result.append(counter)
			elif char == ')':
				val = stack.pop()
				result.append(val)

		return result
