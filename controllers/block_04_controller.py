"""Bloque 4: Entrada y Salida"""
from core.utils import input_float_valido, input_str_valido

class ControladorBloque04:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio Bloque 4 ---")
        
        try:
            
            name = input_str_valido("Introducir nombre: ")
            
            age = input_str_valido("Introducir Edad: ") 
            output.append(f"1. Hello {name}, you are {age} years old.")
            
            
            n1 = input_float_valido("Introduce Num 1: ")
            n2 = input_float_valido("Introduce Num 2: ")
            output.append(f"2. Sum: {n1+n2}, Avg: {(n1+n2)/2}")
            
          
            num_str = input_str_valido("Introducir un número para probar la concatenación: ")
            output.append(f"3. Resultado del num + '5': {num_str + '5'} (It concatenates strings)")
            
        except ValueError as e:
            
            output.append(f"\n[!] Operación abortada: {e}")
            
        return "\n".join(output)