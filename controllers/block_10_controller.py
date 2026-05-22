"""Bloque 10: Diccionarios"""

class ControladorBloque10:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicios: Bloque 10 ---")
        
        persona = {"nombre": "Melanie", "edad": 21, "ciudad": "Milagro"}
        output.append(f"1. Access by []: {persona['nombre']}, Access by get(): {persona.get('ciudad')}")
        
        items_str = ", ".join([f"{k}: {v}" for k, v in persona.items()])
        output.append(f"2. Iterate items: {items_str}")
            
        output.append("3. If you do copia=datos, modifying 'copia' modifies 'datos'. Use datos.copy() to prevent this.")
        
        return "\n".join(output)