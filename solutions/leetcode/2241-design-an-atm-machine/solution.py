class ATM:
    def __init__(self):
        self.notes = [0]*5
        self.values = [20,50,100,200,500]

    def deposit(self, banknotesCount):
        for i,count in enumerate(banknotesCount):
            self.notes[i] += count

    def withdraw(self, amount):
        take = [0]*5
        for i in range(4,-1,-1):
            take[i] = min(self.notes[i],amount//self.values[i])
            amount -= take[i]*self.values[i]
        if amount:
            return [-1]
        for i,count in enumerate(take):
            self.notes[i] -= count
        return take
