import tkinter as tk
from core.menu import Menu
from controllers.block_00_controller import ControladorBloque00
from controllers.block_01_controller import ControladorBloque01
from controllers.block_02_controller import ControladorBloque02
from controllers.block_03_controller import ControladorBloque03
from controllers.block_04_controller import ControladorBloque04
from controllers.block_05_controller import ControladorBloque05
from controllers.block_06_controller import ControladorBloque06
from controllers.block_07_controller import ControladorBloque07
from controllers.block_08_controller import ControladorBloque08
from controllers.block_09_controller import ControladorBloque09
from controllers.block_10_controller import ControladorBloque10
from controllers.block_11_controller import ControladorBloque11
from controllers.block_12_controller import ControladorBloque12
from controllers.block_13_controller import ControladorBloque13
from controllers.block_14_controller import ControladorBloque14
from controllers.block_15_controller import ControladorBloque15
from controllers.block_16_controller import ControladorBloque16
from controllers.block_17_controller import ControladorBloque17

def main():
   
    root = tk.Tk()
    root.title("MENÚ GENERAL - PRÁCTICA POO")
    
    
    root.geometry("600x600+300+100") 
    root.resizable(False, False) 
    
    
    menu_b0_b4 = Menu(root, "Bloques 0 al 4: Fundamentos")
    menu_b0_b4.add_option("00", "Bloque 0: Intro a POO", ControladorBloque00.run)
    menu_b0_b4.add_option("01", "Bloque 1: Constructores", ControladorBloque01.run)
    menu_b0_b4.add_option("02", "Bloque 2: Variables y Tipos", ControladorBloque02.run)
    menu_b0_b4.add_option("03", "Bloque 3: Operadores", ControladorBloque03.run)
    menu_b0_b4.add_option("04", "Bloque 4: Input / Output", ControladorBloque04.run)

    menu_b5_b9 = Menu(root, "Bloques 5 al 9: Control y Colecciones")
    menu_b5_b9.add_option("05", "Bloque 5: Condicionales", ControladorBloque05.run)
    menu_b5_b9.add_option("06", "Bloque 6: Bucles", ControladorBloque06.run)
    menu_b5_b9.add_option("07", "Bloque 7: Funciones", ControladorBloque07.run)
    menu_b5_b9.add_option("08", "Bloque 8: Listas", ControladorBloque08.run)
    menu_b5_b9.add_option("09", "Bloque 9: Tuplas", ControladorBloque09.run)

    menu_b10_b17 = Menu(root, "Bloques 10 al 17: Estructuras Avanzadas")
    menu_b10_b17.add_option("10", "Bloque 10: Diccionarios", ControladorBloque10.run)
    menu_b10_b17.add_option("11", "Bloque 11: Sets", ControladorBloque11.run)
    menu_b10_b17.add_option("12", "Bloque 12: Excepciones", ControladorBloque12.run)
    menu_b10_b17.add_option("13", "Bloque 13: Decoradores", ControladorBloque13.run)
    menu_b10_b17.add_option("14", "Bloque 14: Unpacking", ControladorBloque14.run)
    menu_b10_b17.add_option("15", "Bloque 15: Funciones Orden Superior", ControladorBloque15.run)
    menu_b10_b17.add_option("16", "Bloque 16: Archivos y JSON", ControladorBloque16.run)
    menu_b10_b17.add_option("17", "Bloque 17: Mixins", ControladorBloque17.run)

    
    menu_general = Menu(root, "MENÚ GENERAL - PRÁCTICA POO")
    menu_general.add_option("1", "Ver Bloques del 0 al 4", menu_b0_b4.display)
    menu_general.add_option("2", "Ver Bloques del 5 al 9", menu_b5_b9.display)
    menu_general.add_option("3", "Ver Bloques del 10 al 17", menu_b10_b17.display)

    
    menu_b0_b4.set_parent(menu_general)
    menu_b5_b9.set_parent(menu_general)
    menu_b10_b17.set_parent(menu_general)

   
    menu_general.display()
    root.mainloop()

if __name__ == "__main__":
    main()