"""Bloque 1: El constructor (__init__)"""
from models.entities import Product, Student

class ControladorBloque01:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio Bloque 1 --")
        
        prod1 = Product("P001", "Laptop", 900.0)
        prod2 = Product("P002", "Mouse", 25.0)
        output.append(f"1. Products: {prod1.name} (${prod1.price}), {prod2.name} (${prod2.price})")
        
        try:
            Product("P003", "Error", -10)
        except ValueError as e:
            output.append(f"2. Validation caught successfully: {e}")
            
        student_dict = {"name": "Daniel", "grades": [9, 10]}
        s1 = Student.from_dictionary(student_dict)
        output.append(f"3 y 4. Student from dict: {s1.name}, Grades: {s1.grades}")
        
        return "\n".join(output)