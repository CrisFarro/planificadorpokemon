import itertools

class Sentence:
    """Clase base para representar cualquier sentencia en lógica proposicional."""
    def evaluate(self, model):
        """Evalúa el valor de verdad de la sentencia dado un modelo."""
        raise Exception("No implementado.")

    def formula(self):
        """Devuelve una representación en texto de la fórmula."""
        return ""

    def symbols(self):
        """Devuelve el conjunto de todos los símbolos proposicionales en la sentencia."""
        return set()


class Symbol(Sentence):
    """Representa un símbolo proposicional (ej. 'P', 'Q', 'Elegible')."""
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, Symbol) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def evaluate(self, model):
        try:
            return bool(model[self.name])
        except KeyError:
            raise Exception(f"El símbolo {self.name} no está en el modelo.")

    def formula(self):
        return self.name

    def symbols(self):
        return {self.name}


class Not(Sentence):
    """Representa un operador lógico de negación (NOT)."""
    def __init__(self, operand):
        self.operand = operand

    def evaluate(self, model):
        return not self.operand.evaluate(model)

    def formula(self):
        if isinstance(self.operand, Symbol):
            return "¬" + self.operand.formula()
        return "¬(" + self.operand.formula() + ")"

    def symbols(self):
        return self.operand.symbols()


class And(Sentence):
    """Representa una conjunción lógica (AND) de múltiples sentencias."""
    def __init__(self, *conjuncts):
        self.conjuncts = list(conjuncts)

    def add(self, conjunct):
        self.conjuncts.append(conjunct)

    def evaluate(self, model):
        return all(conjunct.evaluate(model) for conjunct in self.conjuncts)

    def formula(self):
        if len(self.conjuncts) == 1:
            return self.conjuncts[0].formula()
        return "(" + " ∧ ".join(c.formula() for c in self.conjuncts) + ")"

    def symbols(self):
        return set.union(*[c.symbols() for c in self.conjuncts])


class Or(Sentence):
    """Representa una disyunción lógica (OR) de múltiples sentencias."""
    def __init__(self, *disjuncts):
        self.disjuncts = list(disjuncts)

    def evaluate(self, model):
        return any(disjunct.evaluate(model) for disjunct in self.disjuncts)

    def formula(self):
        if len(self.disjuncts) == 1:
            return self.disjuncts[0].formula()
        return "(" + " ∨ ".join(d.formula() for d in self.disjuncts) + ")"

    def symbols(self):
        return set.union(*[d.symbols() for d in self.disjuncts])


class Implication(Sentence):
    """Representa una implicación condicional (Si... entonces...)."""
    def __init__(self, antecedent, consequent):
        self.antecedent = antecedent
        self.consequent = consequent

    def evaluate(self, model):
        return (not self.antecedent.evaluate(model)) or self.consequent.evaluate(model)

    def formula(self):
        return f"({self.antecedent.formula()} → {self.consequent.formula()})"

    def symbols(self):
        return set.union(self.antecedent.symbols(), self.consequent.symbols())


class Biconditional(Sentence):
    """Representa un bicondicional (...si y solo si...)."""
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self, model):
        return self.left.evaluate(model) == self.right.evaluate(model)

    def formula(self):
        return f"({self.left.formula()} ↔ {self.right.formula()})"

    def symbols(self):
        return set.union(self.left.symbols(), self.right.symbols())


def model_check(knowledge, query):
    """
    Comprueba si la Base de Conocimiento (knowledge) conlleva lógicamente
    a la consulta (query) mediante enumeración de tablas de verdad.
    """
    def check_all(knowledge, query, symbols, model):
        if not symbols:
            if knowledge.evaluate(model):
                return query.evaluate(model)
            return True
        else:
            remaining = symbols.copy()
            p = remaining.pop()
            
            model_true = model.copy()
            model_true[p] = True
            
            model_false = model.copy()
            model_false[p] = False
            
            return (check_all(knowledge, query, remaining, model_true) and
                    check_all(knowledge, query, remaining, model_false))

    all_symbols = set.union(knowledge.symbols(), query.symbols())
    return check_all(knowledge, query, all_symbols, {})