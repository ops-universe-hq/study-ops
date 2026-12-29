class ThroneInheritance:
    def __init__(self,kingName):
        self.king=kingName
        self.children={}
        self.dead=set()
    def birth(self,parentName,childName):
        self.children.setdefault(parentName,[]).append(childName)
    def death(self,name):
        self.dead.add(name)
    def getInheritanceOrder(self):
        stack=[self.king]
        out=[]
        while stack:
            x=stack.pop()
            if x not in self.dead: out.append(x)
            stack.extend(reversed(self.children.get(x,[])))
        return out
