"""Bloque 9: Tuplas"""

class ControladorBloque09:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio Bloque 9 ---")
        
        tup = (1, 2, 3, 4)
        try:
            tup[0] = 10
        except TypeError as e:
            output.append(f"1. Tuple error caught: {e} (Tuples are immutable)")
            
        a, b, *resto = (100, 200, 300, 400)
        output.append(f"2. Unpacking: a={a}, b={b}, resto={resto}")
        
        coords = [(1, 2), (3, 4)]
        coords_str = ", ".join([f"x={x}, y={y}" for x, y in coords])
        output.append(f"3. Coords loop: {coords_str}")
        
        return "\n".join(output)