class Solution:
    def validIPAddress(self,queryIP):
        parts=queryIP.split('.')
        if len(parts)==4 and all(x.isdigit() and len(x)<=3 and str(int(x))==x and int(x)<256 for x in parts):
            return 'IPv4'
        parts=queryIP.split(':')
        if len(parts)==8 and all(1<=len(x)<=4 and set(x.lower())<=set('0123456789abcdef') for x in parts):
            return 'IPv6'
        return 'Neither'
