# agent_rules.py
from logic import And, Or, Implication, Not

def construir_base_conocimiento():
    """Definición formal de las reglas de negocio/combate del agente."""
    kb = []

    # REGLA 1: Filtro de Vulnerabilidad Crítica
    # D (Debilidad severa) o no S (Malas estadísticas) -> Desequilibrado
    kb.append(Implication(Or("D", Not("S")), "Desequilibrado"))

    # REGLA 2: Criterio de Equipo Competitivo
    # no D y C (Buena Cobertura) y S y R (Roles listos) -> Competitivo
    kb.append(Implication(And(Not("D"), "C", "S", "R"), "Competitivo"))

    # REGLA 3: Clasificación Estándar / Equilibrada
    # (no D y S y R) y no C -> Equilibrado
    kb.append(Implication(And(Not("D"), "S", "R", Not("C")), "Equilibrado"))

    return kb