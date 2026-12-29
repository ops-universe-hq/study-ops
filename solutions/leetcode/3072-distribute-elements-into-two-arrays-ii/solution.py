class Solution:
    def resultArray(self, nums):
        from sortedcontainers import SortedList
        a,b = [nums[0]],[nums[1]]
        x,y = SortedList(a),SortedList(b)
        for v in nums[2:]:
            l = len(a)-x.bisect_right(v)
            r = len(b)-y.bisect_right(v)
            if l>r or l==r and len(a)<=len(b):
                a.append(v)
                x.add(v)
            else:
                b.append(v)
                y.add(v)
        return a+b
