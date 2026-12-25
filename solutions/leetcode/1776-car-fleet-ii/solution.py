class Solution:
    def getCollisionTimes(self, cars):
        ans = [-1]*len(cars)
        stack = []
        for i in reversed(range(len(cars))):
            x,v = cars[i]
            while stack:
                j = stack[-1]
                y,w = cars[j]
                if v>w and (ans[j]<0 or (y-x)/(v-w)<=ans[j]):
                    ans[i] = (y-x)/(v-w)
                    break
                stack.pop()
            stack.append(i)
        return ans
