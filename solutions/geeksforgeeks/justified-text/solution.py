class Solution:
    def justifyText(self, words, l):
        lines = []
        i = 0
        while i<len(words):
            j = i+1
            size = len(words[i])
            while j<len(words) and size+len(words[j])+j-i<=l:
                size += len(words[j])
                j += 1
            if j==len(words) or j==i+1:
                lines.append(' '.join(words[i:j]).ljust(l))
            else:
                q,r = divmod(l-size,j-i-1)
                line = words[i]
                for k in range(i+1,j):
                    line += ' '*(q+(k-i<=r))+words[k]
                lines.append(line)
            i = j
        return lines
