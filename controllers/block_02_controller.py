"""Bloque 2: Variables y tipos de datos"""

class ControladorBloque02:
    
    @staticmethod
    def run() -> str:
        output = []
        output.append("--- Ejercicio Bloque 2 ---")
        
        my_int, my_float, my_str, my_bool = 10, 3.14, "Hello", True
        my_list, my_dict = [1, 2], {"key": "value"}
        output.append(f"1. Variables declared: Int({my_int}), Str({my_str}), List({my_list})")
        
        nums = [10, 20, 30, 40, 50]
        output.append(f"2. First: {nums[0]}, Last: {nums[-1]}, Slice [1:4]: {nums[1:4]}")
        
        class DataHolder:
            def get_data(self):
                t, l, d = "Python", [1, 2, 3], {"a": 100}
                return f"3. First char: {t[0]}, Last item: {l[-1]}, Dict val: {d['a']}"
                
        output.append(DataHolder().get_data())
        return "\n".join(output)