class SQL:
    def __init__(self, names, columns):
        self.width = dict(zip(names,columns))
        self.tables = {name:{} for name in names}
        self.next_id = {name:1 for name in names}

    def ins(self, name, row):
        if self.width.get(name)!=len(row):
            return False
        self.tables[name][self.next_id[name]] = row
        self.next_id[name] += 1
        return True

    def rmv(self, name, rowId):
        self.tables.get(name,{}).pop(rowId,None)

    def sel(self, name, rowId, columnId):
        row = self.tables.get(name,{}).get(rowId,[])
        return row[columnId-1] if 1<=columnId<=len(row) else '<null>'

    def exp(self, name):
        rows = self.tables.get(name,{})
        return [','.join([str(i)]+row) for i,row in rows.items()]
