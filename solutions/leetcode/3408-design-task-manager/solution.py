class TaskManager:
    def __init__(self, tasks):
        self.tasks = {}
        self.heap = []
        for user,task,priority in tasks:
            self.add(user,task,priority)

    def add(self, userId, taskId, priority):
        import heapq
        self.tasks[taskId] = userId,priority
        heapq.heappush(self.heap,(-priority,-taskId))

    def edit(self, taskId, newPriority):
        self.add(self.tasks[taskId][0],taskId,newPriority)

    def rmv(self, taskId):
        del self.tasks[taskId]

    def execTop(self):
        import heapq
        while self.heap:
            p,t = heapq.heappop(self.heap)
            if -t in self.tasks and self.tasks[-t][1]==-p:
                return self.tasks.pop(-t)[0]
        return -1
