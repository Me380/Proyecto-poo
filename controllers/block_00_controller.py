"""Bloque 0: Introduccion a la POO"""
from models.entities import Person

class ControladorBloque00:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- EJercicio Bloque 0 ---")
        
        output.append("1. Library Classes: Libro, Usuario, Prestamo, Author, Categoría")
        
        p1 = Person("Melanie", 21)
        p2 = Person("Ana", 25)
        p3 = Person("Carlos", 30)
        output.append(f"2. Persons created: {p1.name}, {p2.name}, {p3.name}")
        
        return "\n".join(output)