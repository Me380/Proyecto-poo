"""Bloque 5: Condicionales"""
from core.utils import input_int_valido, input_str_valido

class ControladorBloque05:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio bloque 5 ---")
        
        try:
            num = input_int_valido("Enter number to check parity: ")
            output.append(f"1. The number is: {'Par' if num % 2 == 0 else 'Impar'}")
            
            grade = input_int_valido("Enter grade (0-100): ")
            if grade >= 10: output.append("2. Grado: A")
            elif grade >= 7: output.append("2. Grado: B")
            elif grade >= 5: output.append("2. Grado: C")
            else: output.append("2. Grado: D")
            
            # Usamos nuestra función GUI para evitar congelar la pantalla
            user = input_str_valido("Introducir Username: ") 
            pwd = input_str_valido("Introducir Password: ")
            if user == "admin" and pwd == "123":
                output.append("3. Login: Bienvenido")
            else:
                output.append("3. Login: Acceso denegado")
                
        except ValueError as e:
            # Captura si el usuario cancela en alguna de las ventanitas emergentes
            output.append(f"\n[!] Operación abortada: {e}")
            
        return "\n".join(output)