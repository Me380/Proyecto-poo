"""Bloque 17: Mixins"""
from models.mixins import UniversityStudent

class ControladorBloque17:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio: BLoque 17 ---")
        
        try:
            student = UniversityStudent("Melanie", 21, "mela@gmail.com", [8, 9, 10])
            
            output.append("Validación exitosa: Email y edad correctos.")
            
            output.append(f"1 & 2. Student '{student.name}' created successfully.")
            output.append(f"   -> Average calculated via Mixin: {student.average}")
            
            export_data = {"name": student.name, "email": student.email, "avg": student.average}
            json_str = student.exportar_json(export_data)
            
            output.append(f"3. Exported JSON via Mixin:\n{json_str}")
            
            output.append(f"Exported CSV via Mixin: {student.name},{student.email},{student.average}")
            
        except Exception as e:
            output.append(f"Error testing Mixins: {e}")
        
        return "\n".join(output)