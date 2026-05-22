"""Bloque 16: Archivos y Json"""
import json
import os

class ControladorBloque16:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio: Bloque 16 ---")

        os.makedirs("data", exist_ok=True)
        
        with open("data/test.txt", "w") as f: f.write("Python\n")
        with open("data/test.txt", "r") as f: 
            output.append(f"1. Text read: {f.read().strip()}")
        
        d = {"x": 10, "y": 20}
        with open("data/data.json", "w") as f: json.dump(d, f)
        with open("data/data.json", "r") as f: 
            output.append(f"2. JSON dict read: {json.load(f)}")
        
        users = [{"nombre": "Melanie"}, {"nombre": "Ana"}]
        with open("data/users.json", "w") as f: json.dump(users, f)
        with open("data/users.json", "r") as f:
            loaded = json.load(f)
            output.append("3. Users loaded from list:")
            for u in loaded: 
                output.append(f"   - {u['nombre']}")
                
        return "\n".join(output)