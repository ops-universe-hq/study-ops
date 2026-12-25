class Solution:
    def smallestBeautifulString(self, s: str, k: int) -> str:
        n = len(s)
        s_list = list(s)
        limit = ord('a') + k

        i = n - 1
        while i >= 0:
            val = ord(s_list[i]) + 1
            while val < limit:
                c = chr(val)
                # Check palindromic conditions for length 2 and 3
                if (i >= 1 and c == s_list[i - 1]) or (i >= 2 and c == s_list[i - 2]):
                    val += 1
                    continue
                s_list[i] = c
                break
            else:
                # Need to backtrack
                i -= 1
                continue

            # Found a valid character at index i, now fill the rest greedily
            i += 1
            while i < n:
                val = ord('a')
                while val < limit:
                    c = chr(val)
                    if (i >= 1 and c == s_list[i - 1]) or (i >= 2 and c == s_list[i - 2]):
                        val += 1
                        continue
                    s_list[i] = c
                    break
                i += 1
            return "".join(s_list)

        return ""
