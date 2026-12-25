class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        result = []
        i = 0
        while i < len(words):
            j = i
            letters = 0
            while j < len(words) and letters + len(words[j]) + (j - i) <= maxWidth:
                letters += len(words[j])
                j += 1
            count = j - i
            if j == len(words) or count == 1:
                line = ' '.join(words[i:j])
                result.append(line + ' ' * (maxWidth - len(line)))
            else:
                spaces = maxWidth - letters
                gap, extra = divmod(spaces, count - 1)
                parts = []
                for k in range(count - 1):
                    parts.append(words[i + k])
                    parts.append(' ' * (gap + (k < extra)))
                parts.append(words[j - 1])
                result.append(''.join(parts))
            i = j
        return result
