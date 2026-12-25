class Solution:
	def nthRowOfPascalTriangle(self, n):
	    if n == 1:
	        return [1]

	    MOD = 10**9 + 7
	    row = [1]
	    prev = 1
	    for k in range(1, n):
	        next_val = (prev * (n - k)) // k
	        row.append(next_val)
	        prev = next_val

	    return row
