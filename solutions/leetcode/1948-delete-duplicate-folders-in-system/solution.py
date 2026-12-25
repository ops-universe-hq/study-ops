class Solution:
    def deleteDuplicateFolder(self, paths):
        from collections import Counter
        root = {}
        for path in paths:
            node = root
            for name in path:
                node = node.setdefault(name,{})
        ids = {}
        count = Counter()
        tags = {}
        def visit(node):
            key = tuple((k,visit(v)) for k,v in sorted(node.items()))
            tag = ids.setdefault(key,len(ids))
            tags[id(node)] = tag
            if node:
                count[tag] += 1
            return tag
        visit(root)
        ans = []
        def walk(node,path):
            for k,v in node.items():
                if count[tags[id(v)]]<2:
                    ans.append(path+[k])
                    walk(v,path+[k])
        walk(root,[])
        return ans
