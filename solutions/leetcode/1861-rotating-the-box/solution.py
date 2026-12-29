class Solution:
    def rotateTheBox(self,boxGrid):
        for row in boxGrid:
            j=len(row)-1
            for i in range(j,-1,-1):
                if row[i]=='*': j=i-1
                elif row[i]=='#':
                    row[j],row[i]=row[i],row[j]
                    j-=1
        return list(map(list,zip(*boxGrid[::-1])))
