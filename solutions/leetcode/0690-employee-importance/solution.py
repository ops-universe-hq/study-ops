class Solution:
    def getImportance(self,employees,id):
        data={e.id:e for e in employees}
        stack=[id]
        total=0
        while stack:
            u=data[stack.pop()]
            total+=u.importance
            stack.extend(u.subordinates)
        return total
