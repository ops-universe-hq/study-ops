class Solution:
    def canChange(self, start, target):
        if start.replace('_','')!=target.replace('_',''):
            return False
        first = [(i,x) for i,x in enumerate(start) if x!='_']
        second = [i for i,x in enumerate(target) if x!='_']
        return all(i>=j if x=='L' else i<=j for (i,x),j in zip(first,second))
