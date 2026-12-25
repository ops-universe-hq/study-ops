class Solution:
    def isEscapePossible(self, blocked, source, target):
        walls = set(map(tuple,blocked))
        limit = len(walls)*(len(walls)-1)//2
        def free(start,end):
            seen = {start}
            q = [start]
            for i,j in q:
                if len(seen)>limit or (i,j)==end:
                    return True
                for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0<=x<1000000 and 0<=y<1000000:
                        if (x,y) not in seen and (x,y) not in walls:
                            q.append((x,y))
                            seen.add((x,y))
            return False
        a,b = tuple(source),tuple(target)
        return free(a,b) and free(b,a)
