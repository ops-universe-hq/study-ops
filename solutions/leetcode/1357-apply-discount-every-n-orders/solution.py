class Cashier:
    def __init__(self,n,discount,products,prices):
        self.n=n
        self.d=discount
        self.p=dict(zip(products,prices))
        self.i=0
    def getBill(self,product,amount):
        self.i+=1
        cost=sum(self.p[x]*a for x,a in zip(product,amount))
        return cost if self.i%self.n else cost*(100-self.d)/100
