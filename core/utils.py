"""
Module: core.utils (Versión Interfaz Gráfica - Tkinter)
Description: Validation helpers to ensure all process data is strictly validated via GUI pop-ups.
"""
from tkinter import simpledialog, messagebox

def input_int_valido(mensaje: str) -> int:
    """Abre un pop-up pidiendo un entero válido. Si cancela, permite salir."""
    while True:
        
        valor = simpledialog.askinteger("Entrada de Datos", mensaje)
        
        if valor is not None:
            return valor
        else:
            
            cancelar = messagebox.askyesno("Atención", "No ingresó ningún dato. ¿Desea cancelar el ejercicio actual?")
            if cancelar:
                raise ValueError("Ejercicio cancelado por el usuario.")

def input_float_valido(mensaje: str) -> float:
    """Abre un pop-up pidiendo un decimal válido. Si cancela, permite salir."""
    while True:
        
        valor = simpledialog.askfloat("Entrada de Datos", mensaje)
        
        if valor is not None:
            return valor
        else:
            cancelar = messagebox.askyesno("Atención", "No ingresó ningún dato. ¿Desea cancelar el ejercicio actual?")
            if cancelar:
                raise ValueError("Ejercicio cancelado por el usuario.")

def input_str_valido(mensaje: str) -> str:
    """Abre un pop-up pidiendo texto (strings). Evita que ingresen campos vacíos."""
    while True:
        valor = simpledialog.askstring("Entrada de Datos", mensaje)
        
        if valor is not None and valor.strip() != "":
            return valor.strip()
        elif valor is not None and valor.strip() == "":
            messagebox.showwarning("Dato Vacío", "Por favor, ingrese un texto válido.")
        else:
            cancelar = messagebox.askyesno("Atención", "No ingresó ningún dato. ¿Desea cancelar el ejercicio actual?")
            if cancelar:
                raise ValueError("Ejercicio cancelado por el usuario.")