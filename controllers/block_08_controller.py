"""Bloque 8: listas"""

class ControladorBloque08:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio Bloque 8 ---")
        
        lista = []
        lista.append(10); lista.append(5); lista.append(8)
        lista.sort()
        output.append(f"1. Created and Sorted list: {lista}")
        
        nums = [5, 3, 8, 1, 9, 3]
        output.append(f"2. List: {nums} -> Sum: {sum(nums)}, Max: {max(nums)}, Min: {min(nums)}")
        
        copia = lista
        copia.append(4)
        output.append(f"3. After appending to 'copia', original also changes: {lista}. They share the same memory reference.")
        
        return "\n".join(output)