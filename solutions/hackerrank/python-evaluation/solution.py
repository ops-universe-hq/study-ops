import ast
var=input()
tree=ast.parse(var,mode='eval')
allowed={'print':print,'sum':sum,'range':range,'len':len,'abs':abs,'max':max,'min':min,'pow':pow,'round':round,'str':str,'int':int,'list':list,'sorted':sorted}
for node in ast.walk(tree):
    if isinstance(node,ast.Attribute): raise ValueError
    if isinstance(node,ast.Name) and node.id not in allowed: raise ValueError
eval(var,{'__builtins__':{}},allowed)
