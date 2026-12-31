class Solution:
    def isValid(self, mat):
        seen = set()
        for i,row in enumerate(mat):
            for j,x in enumerate(row):
                if x:
                    for key in ((0,i,x),(1,j,x),(2,i//3,j//3,x)):
                        if key in seen:
                            return False
                        seen.add(key)
        return True
