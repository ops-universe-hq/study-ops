class solution:
    def uniqueNumbers(self, l, r):
        return [x for x in range(l,r+1) if len(set(str(x)))==len(str(x))]
