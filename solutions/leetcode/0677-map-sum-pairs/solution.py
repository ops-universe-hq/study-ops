class MapSum:
    def __init__(self):
        self.d={}
    def insert(self,key,val):
        self.d[key]=val
    def sum(self,prefix):
        return sum(v for k,v in self.d.items() if k.startswith(prefix))
