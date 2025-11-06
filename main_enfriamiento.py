"""
Punto de entrada directo para el Modelo de Enfriamiento de Newton.
(Si quieres abrir solo este modelo sin el menú)
"""
import tkinter as tk
from interfaces.gui import ModeloNewtonGUI

def main():
    """Función principal para ejecutar la aplicación."""
    root = tk.Tk()
    app = ModeloNewtonGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
