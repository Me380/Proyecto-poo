"""
Module: models.entities
Description: Base classes for the OOP exercises.
"""
class Person:
    """Bloque 0: Introducción a la POO"""
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

class Product:
    """Bloque 1: el contrcutor_init_"""
    def __init__(self, code: str, name: str, price: float):
        if price < 0:
            raise ValueError("Price cannot be negative.")
        self.code = code
        self.name = name
        self.price = price

class Student:
    """Bloque 1: Clase estudiante con lista por defecto y classmethod"""
    def __init__(self, name: str, grades=None):
        self.name = name
        self.grades = grades if grades is not None else []

    @classmethod
    def from_dictionary(cls, data: dict):
        return cls(data["name"], data.get("grades"))