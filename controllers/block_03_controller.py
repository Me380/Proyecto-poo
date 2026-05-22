"""Bloque 3: Operadores"""

class ControladorBloque03:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio Bloque 3 ---")
        
        a, b = 20, 4
        output.append(f"1. Arithmetic: a+b={a+b}, a-b={a-b}, a*b={a*b}, a/b={a/b}, a//b={a//b}, a%b={a%b}, a**b={a**b}")
        
        l1, l2 = [1, 2], [1, 2]
        output.append(f"2. '==' is {l1 == l2} (same value), 'is' is {l1 is l2} (different memory ref)")
        
        x = 2 + 1 * 2 % 2 + (2 ** 1) // 2
        output.append(f"3. Evaluation of x is {x}. Order: Power -> Modulo -> Floor Div -> Additions.")
        
        return "\n".join(output)