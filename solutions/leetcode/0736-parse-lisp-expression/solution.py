class Solution:
    def evaluate(self, expression):
        import re
        tokens = re.findall(r'[()]|[^() ]+',expression)[::-1]
        def parse(env):
            t = tokens.pop()
            if t!='(':
                return env[t] if t[0].isalpha() else int(t)
            op = tokens.pop()
            if op=='let':
                env = env.copy()
                while tokens[-1][0].isalpha() and tokens[-2]!=')':
                    var = tokens.pop()
                    env[var] = parse(env)
                value = parse(env)
            else:
                a,b = parse(env),parse(env)
                value = a+b if op=='add' else a*b
            tokens.pop()
            return value
        return parse({})
