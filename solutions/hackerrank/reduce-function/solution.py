def product(fracs):
    from functools import reduce
    t = reduce(lambda a,b: a*b,fracs)
    return t.numerator, t.denominator
