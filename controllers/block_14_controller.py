"""Bloque 14: Unpacking"""

class ControladorBloque14:
    
    @staticmethod
    def mult(a, b, c): 
        return a * b * c

    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio: BLoque 14 ---")
        
        primera, *mitad, ultima = (10, 20, 30, 40)
        output.append(f"1. Unpacked: primera={primera}, mitad={mitad}, ultima={ultima}")
        
        lista = [2, 3, 4]
        output.append(f"2. Unpacking list to function (*lista): result = {ControladorBloque14.mult(*lista)}")
        
        d1, d2 = {"a": 1}, {"b": 2}
        output.append(f"3. Combined dict (**d1, **d2): { {**d1, **d2} }")
        
        return "\n".join(output)