"""Bloque 6: Bucles (for/while)"""

class ControladorBloque06:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio Bloque 6 ---")
        
        i = 1
        while_res = []
        while i <= 10:
            while_res.append(str(i))
            i += 1
        output.append(f"1. While loop 1-10: {', '.join(while_res)}")
            
        fruits = ["Manzana", "Banana", "Cereza"]
        enum_res = [f"Idx: {idx}, Fruit: {f}" for idx, f in enumerate(fruits)]
        output.append(f"2. Enumerate fruits:\n   " + "\n   ".join(enum_res))
            
        squares = [x**2 for x in range(1, 11) if x % 2 == 0]
        output.append(f"3. Even squares (List Comprehension): {squares}")
        
        return "\n".join(output)