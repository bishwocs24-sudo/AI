def is_variable(x):
    return isinstance(x, str) and x[0].islower()

def occurs_in(var, term, subst):
    if var == term:
        return True
    if is_variable(term) and term in subst:
        return occurs_in(var, subst[term], subst)
    if isinstance(term, list):
        return any(occurs_in(var, t, subst) for t in term)
    return False

def apply_subst(term, subst):
    if is_variable(term):
        if term in subst:
            return apply_subst(subst[term], subst)
        return term
    if isinstance(term, list):
        return [apply_subst(t, subst) for t in term]
    return term

def unify(x, y, subst=None):
    if subst is None:
        subst = {}
    x = apply_subst(x, subst)
    y = apply_subst(y, subst)

    if x == y:
        return subst
    if is_variable(x):
        if occurs_in(x, y, subst):
            return None
        subst[x] = y
        return subst
    if is_variable(y):
        if occurs_in(y, x, subst):
            return None
        subst[y] = x
        return subst
    if isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            return None
        for xi, yi in zip(x, y):
            subst = unify(xi, yi, subst)
            if subst is None:
                return None
        return subst
    return None

expr1 = ['Knows', 'x', ['Father', 'y']]
expr2 = ['Knows', 'John', ['Father', 'John']]

print("Expression 1:", expr1)
print("Expression 2:", expr2)
result = unify(expr1, expr2)
if result is not None:
    print("Unification successful!")
    print("Substitution:", result)
else:
    print("Unification failed.")
