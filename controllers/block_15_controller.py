"""Bloque 15: Funciones de orden superior"""
from functools import reduce

class ControladorBloque15:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio: Bloque 15 ---")
        
        mapped = list(map(lambda x: x+1, [2, 4, 6]))
        output.append(f"1. map (+1 to [2,4,6]): {mapped}")
        
        filtered = list(filter(lambda x: x>3, [1, 2, 3, 4, 5]))
        output.append(f"2. filter (>3 from [1,2,3,4,5]): {filtered}")
        
        reduced = reduce(lambda x,y: x*y, [1, 2, 3, 4])
        output.append(f"3. reduce (multiply all in [1,2,3,4]): {reduced}")
        
        return "\n".join(output)