class Solution:
    def countValidWords(self, sentence: str) -> int:
        tokens = sentence.split()
        count = 0

        for token in tokens:
            has_hyphen = False
            valid = True
            n = len(token)

            for i, ch in enumerate(token):
                if ch.isdigit():
                    valid = False
                    break
                elif ch in "!.,":
                    if i != n - 1:
                        valid = False
                        break
                elif ch == '-':
                    if has_hyphen:
                        valid = False
                        break
                    # Must be surrounded by lowercase characters
                    if i == 0 or i == n - 1 or not token[i-1].islower() or not token[i+1].islower():
                        valid = False
                        break
                    has_hyphen = True
                elif not ch.islower():
                    valid = False
                    break

            if valid:
                count += 1

        return count
