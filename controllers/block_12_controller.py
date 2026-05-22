"""Bloque 12: Excepciones"""
from core.utils import input_str_valido

class ControladorBloque12:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio: Bloque 12 ---")
        
        output.append("Testing Division (handles ValueError and ZeroDivisionError)...")
        try:
           
            val_str = input_str_valido("Enter an integer for division (e.g., 0 to trigger error): ")
            val = int(val_str)
            output.append(f"Result of 10/{val} = {10 / val}")
            
        except ValueError as e:
           
            if str(e) == "Ejercicio cancelado por el usuario.":
                output.append(f"\n[!] Operación abortada: {e}")
            else:
                output.append("1. Caught ValueError: Input was not a valid integer.")
                
        except ZeroDivisionError:
            output.append("3. Caught ZeroDivisionError: Cannot divide by zero.")
            
        try:
            arr = [1, 2, 3]
            _ = arr[5]
        except IndexError:
            output.append("2. Caught IndexError: Tried to access index 5 in a 3-element list.")
            
        return "\n".join(output)