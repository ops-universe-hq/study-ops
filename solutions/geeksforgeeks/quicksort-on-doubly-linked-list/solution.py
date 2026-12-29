class Solution:
    def quickSort(self, head):
        nodes = []
        cur = head
        while cur:
            nodes.append(cur)
            cur = cur.next
        stack = [(0,len(nodes)-1)]
        while stack:
            l,r = stack.pop()
            i,j = l,r
            pivot = nodes[(l+r)//2].data
            while i<=j:
                while nodes[i].data<pivot: i += 1
                while nodes[j].data>pivot: j -= 1
                if i<=j:
                    nodes[i].data,nodes[j].data = nodes[j].data,nodes[i].data
                    i,j = i+1,j-1
            if l<j: stack.append((l,j))
            if i<r: stack.append((i,r))
        return head
