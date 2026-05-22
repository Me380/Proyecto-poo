"""Bloque 11: Conjuntos(Set)"""

class ControladorBloque11:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio: Bloque 11 ---")
        
        A = {1, 2, 3}; B = {3, 4, 5}
        output.append(f"1. Union: {A|B}, Intersec: {A&B}, Diff: {A-B}")
        
        lista_dup = [1, 2, 2, 3, 3, 3, 4]
        output.append(f"2. Remove duplicates using set(): {list(set(lista_dup))}")
        
        sym_diff = (A|B) - (A&B)
        output.append(f"3. (A|B) - (A&B) is {sym_diff}. This is the symmetric difference.")
        
        return "\n".join(output)