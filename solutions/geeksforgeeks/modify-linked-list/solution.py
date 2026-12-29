class Solution:
    def modifyTheList(self, head):
        nodes = []
        cur = head
        while cur:
            nodes.append(cur)
            cur = cur.next
        for i in range(len(nodes)//2):
            a,b = nodes[i],nodes[~i]
            a.data,b.data = b.data-a.data,a.data
        return head
