class Solution:
    def maxCourses(self, total, cost):
        cash = [total]
        for price in cost:
            loss = (price+9)//10
            for i in range(len(cash)-1, -1, -1):
                if cash[i] >= price:
                    left = cash[i]-loss
                    if i+1 == len(cash):
                        cash.append(left)
                    elif left > cash[i+1]:
                        cash[i+1] = left
        return len(cash)-1
