from html.parser import HTMLParser
class Parser(HTMLParser):
    def attrs(self,attrs):
        for k,v in attrs: print('->',k,'>',v)
    def handle_starttag(self,tag,attrs):
        print('Start :',tag)
        self.attrs(attrs)
    def handle_endtag(self,tag): print('End   :',tag)
    def handle_startendtag(self,tag,attrs):
        print('Empty :',tag)
        self.attrs(attrs)
Parser().feed('\n'.join(input() for _ in range(int(input()))))
