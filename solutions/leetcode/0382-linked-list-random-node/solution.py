class Solution:
    def __init__(self,head):
        self.values=[]
        while head:
            self.values.append(head.val)
            head=head.next
    def getRandom(self):
        import random
        return random.choice(self.values)
