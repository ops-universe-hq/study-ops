class Solution:
    def maskPII(self, s: str) -> str:
        if "@" in s:
            name, domain = s.lower().split("@")
            return name[0] + "*****" + name[-1] + "@" + domain
        digits = "".join(c for c in s if c.isdigit())
        prefix = "+" + "*" * (len(digits)-10) + "-" if len(digits) > 10 else ""
        return prefix + "***-***-" + digits[-4:]
