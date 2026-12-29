class Solution:
    def pushDominoes(self,dominoes):
        a=list('L'+dominoes+'R')
        i=0
        for j in range(1,len(a)):
            if a[j]=='.': continue
            if a[i]==a[j]:
                a[i+1:j]=[a[i]]*(j-i-1)
            elif a[i]=='R':
                for d in range(1,(j-i+1)//2):
                    a[i+d]='R'
                    a[j-d]='L'
            i=j
        return ''.join(a[1:-1])
