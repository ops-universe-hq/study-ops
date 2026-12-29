class Solution:
    def invalidTransactions(self,transactions):
        from collections import defaultdict
        history=defaultdict(list)
        bad=set()
        for i,s in enumerate(transactions):
            name,time,amount,city=s.split(',')
            time=int(time)
            if int(amount)>1000: bad.add(i)
            for j,t,c in history[name]:
                if city!=c and abs(time-t)<=60:
                    bad.update([i,j])
            history[name].append((i,time,city))
        return [transactions[i] for i in bad]
