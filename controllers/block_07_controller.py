"""Bloque 7: Funciones"""

class ControladorBloque07:
    
    @staticmethod
    def doble(x): 
        return x * 2
        
    @staticmethod
    def sum_list(*args): 
        return sum(args)
        
    @staticmethod
    def factorial(n):
        if n == 0: return 1
        
        return n * ControladorBloque07.factorial(n - 1)

    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio Bloque 7 ---")
        
        output.append(f"1. Doble de 10: {ControladorBloque07.doble(10)}")
        
        output.append(f"2. Suma usando *args (1,2,3,4,5): {ControladorBloque07.sum_list(1, 2, 3, 4, 5)}")
        
        output.append(f"3. Factorial de 5: {ControladorBloque07.factorial(5)}")
        
        return "\n".join(output)