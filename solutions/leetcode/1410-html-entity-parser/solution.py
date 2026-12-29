class Solution:
    def entityParser(self,text):
        for name,c in [('quot',34),('apos',39),('gt',62),('lt',60),('frasl',47),('amp',38)]:
            text=text.replace('&'+name+';',chr(c))
        return text
