"""
Punto de entrada principal para la aplicación de Modelos de Ecuaciones Diferenciales.
Muestra un menú para elegir entre diferentes modelos.
"""
import tkinter as tk
from interfaces.menu_principal import MenuPrincipal

def main():
    """Función principal para ejecutar la aplicación."""
    root = tk.Tk()
    app = MenuPrincipal(root)
    root.mainloop()

if __name__ == "__main__":
    main()
