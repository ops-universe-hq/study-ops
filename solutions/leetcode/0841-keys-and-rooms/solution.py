class Solution:
    def canVisitAllRooms(self, rooms):
        seen={0}
        stack=[0]
        while stack:
            for v in rooms[stack.pop()]:
                if v not in seen:
                    stack.append(v)
                    seen.add(v)
        return len(seen)==len(rooms)
