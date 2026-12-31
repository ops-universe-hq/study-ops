class InsertReplaceDS:
    def __init__(self):
        self.items=[]
    def insert(self,x):
        self.items.append(x)
    def print(self):
        print(*self.items,end="")
    def replace(self,x,sequence):
        i=self.items.index(x)
        self.items[i:i+1]=sequence
