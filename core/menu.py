"""
Module: core.menu
"""
import tkinter as tk
from tkinter import messagebox

class Menu:
    def __init__(self, root, title):
        self.root = root
        self.title = title
        self.options = {}
        self.parent = None

    def set_parent(self, parent_menu):
        """Define el menú anterior para poder regresar."""
        self.parent = parent_menu

    def add_option(self, key, label, action):
        """Añade una opción al menú vinculada a un método."""
        self.options[key] = {'label': label, 'action': action}

    def display(self):
        """Dibuja la pantalla actual usando coordenadas (x, y)."""
        
        
        for widget in self.root.winfo_children():
            widget.destroy()
            
        
        lbl_title = tk.Label(self.root, text=self.title.upper(), font=("Arial", 14, "bold"))
        lbl_title.place(x=100, y=20) 

        
        lbl_sep = tk.Label(self.root, text="=" * 60)
        lbl_sep.place(x=100, y=50)

        
        y_pos = 80 
        
        for key, data in self.options.items():
            btn_text = f"{key}. {data['label']}"
            
            
            btn = tk.Button(self.root, text=btn_text, width=40, anchor="w", padx=20,
                            command=lambda a=data['action']: self.execute_action(a))
            
            btn.place(x=130, y=y_pos) 
            y_pos += 35 

        
        lbl_sep_fin = tk.Label(self.root, text="=" * 60)
        lbl_sep_fin.place(x=100, y=y_pos + 10)

        
        btn_back_text = "Regresar al Menú Principal" if self.parent else "Salir de la Aplicación"
        btn_back = tk.Button(self.root, text=btn_back_text, width=40, bg="#ff4d4d", fg="white", font=("Arial", 10, "bold"),
                             command=self.go_back)
        btn_back.place(x=130, y=y_pos + 40) 

    def execute_action(self, action):
        """Ejecuta el bloque y muestra el resultado en una ventana emergente."""
        try:
            result = action()
            
            
            if isinstance(result, str):
                messagebox.showinfo("Resultado del Ejercicio", result)
                
        except Exception as e:
            messagebox.showerror("Error", f"Se produjo un error al ejecutar:\n{e}")

    def go_back(self):
        """Lógica para regresar a la pantalla anterior o cerrar el programa."""
        if self.parent:
            self.parent.display() 
        else:
            self.root.destroy() 