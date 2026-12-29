def quickSort(head):
    nodes = []
    while head:
        nodes.append(head)
        head = head.next
    stack = [(0,len(nodes)-1)] if nodes else []
    while stack:
        l,r = stack.pop()
        i,j = l,r
        p = nodes[(l+r)//2].data
        while i<=j:
            while nodes[i].data<p: i += 1
            while nodes[j].data>p: j -= 1
            if i<=j:
                nodes[i],nodes[j] = nodes[j],nodes[i]
                i,j = i+1,j-1
        if l<j: stack.append((l,j))
        if i<r: stack.append((i,r))
    for node in reversed(nodes):
        node.next,head = head,node
    return head
