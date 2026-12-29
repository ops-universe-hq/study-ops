def get_attr_number(node):
    return sum(len(e.attrib) for e in node.iter())
