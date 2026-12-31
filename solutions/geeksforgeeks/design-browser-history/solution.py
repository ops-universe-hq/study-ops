class BrowserHistory:
    def __init__(self,homepage):
        self.urls=[homepage]
        self.i=0
    def visit(self,url):
        self.i+=1
        del self.urls[self.i:]
        self.urls.append(url)
    def back(self,steps):
        self.i=max(0,self.i-steps)
        return self.urls[self.i]
    def forward(self,steps):
        self.i=min(len(self.urls)-1,self.i+steps)
        return self.urls[self.i]
