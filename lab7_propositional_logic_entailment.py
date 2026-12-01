from itertools import product

def parse_expr(expr, assignment):
    expr = expr.strip()
    if expr.startswith('NOT '):
        return not parse_expr(expr[4:], assignment)
    if ' AND ' in expr:
        parts = expr.split(' AND ', 1)
        return parse_expr(parts[0], assignment) and parse_expr(parts[1], assignment)
    if ' OR ' in expr:
        parts = expr.split(' OR ', 1)
        return parse_expr(parts[0], assignment) or parse_expr(parts[1], assignment)
    if ' => ' in expr:
        parts = expr.split(' => ', 1)
        return (not parse_expr(parts[0], assignment)) or parse_expr(parts[1], assignment)
    if ' <=> ' in expr:
        parts = expr.split(' <=> ', 1)
        l = parse_expr(parts[0], assignment)
        r = parse_expr(parts[1], assignment)
        return l == r
    return assignment.get(expr.strip(), False)

def get_symbols(sentences):
    symbols = set()
    for s in sentences:
        for word in s.replace('NOT ', '').replace(' AND ', ' ').replace(' OR ', ' ').replace(' => ', ' ').replace(' <=> ', ' ').split():
            if word.isupper():
                symbols.add(word)
    return list(symbols)

def tt_entails(kb, query):
    sentences = kb + [query]
    symbols = get_symbols(sentences)
    for values in product([True, False], repeat=len(symbols)):
        assignment = dict(zip(symbols, values))
        if all(parse_expr(s, assignment) for s in kb):
            if not parse_expr(query, assignment):
                return False
    return True

knowledge_base = [
    'P => Q',
    'P'
]
query = 'Q'

print("Knowledge Base:")
for fact in knowledge_base:
    print(" ", fact)
print("Query:", query)
result = tt_entails(knowledge_base, query)
print(f"Does KB entail '{query}'?", result)
