"""
Punto de entrada para la aplicación del Modelo de Desintegración Radioactiva.
"""
import tkinter as tk
from interfaces.gui_radioactivo import DesintegracionRadioactivaGUI

def main():
    """Función principal para ejecutar la aplicación."""
    root = tk.Tk()
    app = DesintegracionRadioactivaGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
