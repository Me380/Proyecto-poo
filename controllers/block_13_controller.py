"""Bloque 13: Decoradores"""

class ControladorBloque13:
    
    @staticmethod
    def log_start(func):
        """Prints 'Iniciando...' before execution"""
        def wrapper(*args, **kwargs):
            msg = "Iniciando..."
            res = func(*args, **kwargs)
            return f"{msg}\nResult: {res}"
        return wrapper

    @staticmethod
    def validate_positive(func):
        """Verifies positive argument """
        def wrapper(n):
            if n < 0: raise ValueError("Must be positive")
            return func(n)
        return wrapper

    @staticmethod
    def run() -> str:
        
       
        @ControladorBloque13.log_start
        @ControladorBloque13.validate_positive
        def get_square(n):
            return n ** 2

        output = []
        output.append("--- Ejercicio: Bloque 13 ---")
        
        output.append("1 & 2. Decorators applied to get_square(4):")
       
        output.append(str(get_square(4)))
        
        output.append("\n3. Analyzing @log on suma(a,b):")
        output.append("It will first execute the wrapper (printing 'Llamando función...'), and then return the actual sum result (5).")
        
        return "\n".join(output)