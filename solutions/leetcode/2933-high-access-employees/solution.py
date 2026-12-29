class Solution:
    def findHighAccessEmployees(self, access_times):
        from collections import defaultdict
        times = defaultdict(list)
        for name,time in access_times:
            times[name].append(int(time[:2])*60+int(time[2:]))
        ans = []
        for name,row in times.items():
            row.sort()
            if any(b-a<60 for a,b in zip(row,row[2:])):
                ans.append(name)
        return ans
