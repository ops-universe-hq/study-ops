class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        dic = {}
        for item in s:
            dic[item] = dic.get(item, 0) + 1
        for item in t:
            if dic.get(item, 0) == 0:
                return item
            else:
               dic[item] -= 1
