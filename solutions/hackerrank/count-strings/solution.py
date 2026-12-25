import sys
from collections import defaultdict, deque
MOD = 10**9 + 7

class Parser:
    def __init__(self, pattern):
        self.s, self.i, self.nodes = pattern, 0, []
    def node(self, edges=None):
        self.nodes.append(edges or [])
        return len(self.nodes) - 1
    def parse(self):
        start, end = self.expression()
        return start, end, self.nodes
    def expression(self):
        start, end = self.sequence()
        while self.i < len(self.s) and self.s[self.i] == '|':
            self.i += 1
            b, e = self.sequence()
            ns, ne = self.node(), self.node()
            self.nodes[ns].extend([(None, start), (None, b)])
            self.nodes[end].append((None, ne))
            self.nodes[e].append((None, ne))
            start, end = ns, ne
        return start, end
    def sequence(self):
        parts = []
        while self.i < len(self.s) and self.s[self.i] not in ')|':
            parts.append(self.factor())
        if not parts:
            a, b = self.node(), self.node()
            self.nodes[a].append((None, b))
            return a, b
        a, b = parts[0]
        for c, d in parts[1:]:
            self.nodes[b].append((None, c))
            b = d
        return a, b
    def factor(self):
        if self.s[self.i] == '(':
            self.i += 1
            a, b = self.expression()
            self.i += 1
        else:
            ch = self.s[self.i]
            self.i += 1
            a, b = self.node(), self.node()
            self.nodes[a].append((ch, b))
        if self.i < len(self.s) and self.s[self.i] == '*':
            self.i += 1
            x, y = self.node(), self.node()
            self.nodes[x].extend([(None, a), (None, y)])
            self.nodes[b].extend([(None, a), (None, y)])
            a, b = x, y
        return a, b

def closure(nodes, states):
    stack = list(states)
    seen = set(states)
    while stack:
        u = stack.pop()
        for ch, v in nodes[u]:
            if ch is None and v not in seen:
                seen.add(v); stack.append(v)
    return frozenset(seen)

def mul(a, b):
    n = len(a)
    out = [[0]*n for _ in range(n)]
    for i in range(n):
        for k, x in enumerate(a[i]):
            if x:
                for j, y in enumerate(b[k]):
                    if y:
                        out[i][j] = (out[i][j] + x*y) % MOD
    return out

def vmul(v, a):
    n = len(v)
    out = [0]*n
    for i, x in enumerate(v):
        if x:
            for j, y in enumerate(a[i]):
                if y:
                    out[j] = (out[j] + x*y) % MOD
    return out

def solve(pattern, n):
    start, accept, nodes = Parser(pattern).parse()
    initial = closure(nodes, [start])
    states = [initial]
    ids = {initial: 0}
    trans = []
    q = deque([initial])
    while q:
        state = q.popleft()
        row = []
        for ch in 'ab':
            dest = set()
            for u in state:
                for label, v in nodes[u]:
                    if label == ch:
                        dest.add(v)
            dest = closure(nodes, dest)
            if dest not in ids:
                ids[dest] = len(states); states.append(dest); q.append(dest)
            row.append(ids[dest])
        trans.append(row)
    size = len(states)
    matrix = [[0]*size for _ in range(size)]
    for i, (a, b) in enumerate(trans):
        matrix[i][a] = (matrix[i][a] + 1) % MOD
        matrix[i][b] = (matrix[i][b] + 1) % MOD
    vec = [0]*size; vec[0] = 1
    while n:
        if n & 1:
            vec = vmul(vec, matrix)
        n >>= 1
        if n:
            matrix = mul(matrix, matrix)
    return sum(vec[i] for i, st in enumerate(states) if accept in st) % MOD

it = iter(sys.stdin.read().split())
t = int(next(it))
for _ in range(t):
    pattern, n = next(it), int(next(it))
    print(solve(pattern, n))
