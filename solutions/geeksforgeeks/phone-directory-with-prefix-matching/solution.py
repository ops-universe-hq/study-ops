class Solution:

    def displayContacts(self, contact: list[str], s: str) -> list[list[str]]:
        unique_contacts = sorted(list(set(contact)))
        res = []
        prefix = ""
        for char in s:
            prefix += char
            current_matches = []
            for c in unique_contacts:
                if c.startswith(prefix):
                    current_matches.append(c)
            if current_matches:
                res.append(current_matches)
            else:
                res.append(["0"])
        return res
