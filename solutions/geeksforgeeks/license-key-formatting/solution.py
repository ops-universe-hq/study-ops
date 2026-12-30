class Solution:
    def reFormatString(self, s, k):
        a = s.replace('-','').upper()[::-1]
        return '-'.join(a[i:i+k] for i in range(0,len(a),k))[::-1]
