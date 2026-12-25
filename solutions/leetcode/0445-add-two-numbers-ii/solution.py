class Solution:
    def addTwoNumbers(self,l1,l2):
        def digits(p):
            a=[]
            while p:
                a.append(p.val)
                p=p.next
            return a
        a,b=digits(l1),digits(l2)
        carry=0
        head=None
        while a or b or carry:
            if a: carry+=a.pop()
            if b: carry+=b.pop()
            carry,x=divmod(carry,10)
            head=ListNode(x,head)
        return head
