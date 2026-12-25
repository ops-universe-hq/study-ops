class Link:
    def __init__(self,val=None,nxt=None):
        self.val=val
        self.next=nxt

class MyLinkedList:
    def __init__(self):
        self.head=Link()
        self.n=0
    def prev(self,index):
        p=self.head
        for _ in range(index): p=p.next
        return p
    def get(self,index):
        if not 0<=index<self.n: return -1
        return self.prev(index).next.val
    def addAtHead(self,val):
        self.addAtIndex(0,val)
    def addAtTail(self,val):
        self.addAtIndex(self.n,val)
    def addAtIndex(self,index,val):
        if index>self.n: return
        p=self.prev(index)
        p.next=Link(val,p.next)
        self.n+=1
    def deleteAtIndex(self,index):
        if not 0<=index<self.n: return
        p=self.prev(index)
        p.next=p.next.next
        self.n-=1
