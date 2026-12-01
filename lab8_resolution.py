def negate(literal):
    if literal.startswith('~'):
        return literal[1:]
    return '~' + literal

def resolve(ci, cj):
    resolvents = set()
    for literal in ci:
        if negate(literal) in cj:
            resolvent = (ci - {literal}) | (cj - {negate(literal)})
            resolvents.add(frozenset(resolvent))
    return resolvents

def resolution(kb_clauses, query):
    negated_query = {negate(query)}
    clauses = set(frozenset(c) for c in kb_clauses)
    clauses.add(frozenset(negated_query))

    while True:
        new_clauses = set()
        clause_list = list(clauses)
        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                resolvents = resolve(set(clause_list[i]), set(clause_list[j]))
                if frozenset() in resolvents:
                    return True
                new_clauses |= resolvents
        if new_clauses.issubset(clauses):
            return False
        clauses |= new_clauses

kb_clauses = [
    {'~P', 'Q'},
    {'P'}
]
query = 'Q'

print("Knowledge Base Clauses:")
for clause in kb_clauses:
    print(" ", clause)
print("Query:", query)
result = resolution(kb_clauses, query)
print(f"Query '{query}' proved by resolution:", result)
