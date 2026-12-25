class Solution:
    def nthGeekyNumber(self, n, geekNum):
        k = len(geekNum)
        if n <= k:
            return geekNum[n - 1]

        # We can use a sliding window sum or just a list to keep track of the sequence
        seq = list(geekNum)
        current_sum = sum(seq)

        for i in range(k + 1, n + 1):
            next_term = current_sum
            current_sum += next_term - seq[0]
            seq.pop(0)
            seq.append(next_term)

        return seq[-1]
