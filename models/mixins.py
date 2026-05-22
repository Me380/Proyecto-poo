"""
Module: models.mixins
"""
import json

class PromedioMixin:
    def calcular_promedio(self, notas: list) -> float:
        if not notas: return 0.0
        return sum(notas) / len(notas)

class ValidacionMixin:
    def validar_email(self, correo: str) -> str:
        if "@" not in correo or ".com" not in correo:
            raise ValueError("Formato de correo invalido.")
        return correo
        
    def validar_edad(self, edad: int) -> int:
        if edad < 18:
            raise ValueError("Debes tener 18 o mas.")
        return edad

class ExportarMixin:
    def exportar_json(self, datos: dict) -> str:
        return json.dumps(datos, indent=2)

class UniversityStudent(PromedioMixin, ValidacionMixin, ExportarMixin):
    """Clase que combina todos los Mixins para el Bloque 17."""
    def __init__(self, name: str, age: int, email: str, grades: list):
        self.name = name
        self.age = self.validar_edad(age)
        self.email = self.validar_email(email)
        self.grades = grades
        self.average = self.calcular_promedio(grades)