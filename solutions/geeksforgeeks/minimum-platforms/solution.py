class Solution:
    def minPlatform(self, arr, dep):
        arrivals = sorted(arr)
        departures = sorted(dep)
        i = j = 0
        occupied = answer = 0
        n = len(arrivals)
        while i < n:
            if arrivals[i] <= departures[j]:
                occupied += 1
                answer = max(answer, occupied)
                i += 1
            else:
                occupied -= 1
                j += 1
        return answer
