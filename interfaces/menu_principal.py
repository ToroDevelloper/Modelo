"""
MENÚ PRINCIPAL - MODELOS DE ECUACIONES DIFERENCIALES
====================================================

Aplicación principal que permite elegir entre diferentes modelos:
1. Modelo de Enfriamiento de Newton
2. Modelo de Desintegración Radioactiva

Autor: Asistente IA
Fecha: 2025-11-06
"""

import tkinter as tk
from tkinter import ttk
import subprocess
import sys
import os

class MenuPrincipal:
    """
    Menú principal para seleccionar entre diferentes modelos
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Modelos de Ecuaciones Diferenciales")
        self.root.geometry("900x700")
        
        # Colores del tema moderno
        self.colors = {
            'bg_primary': '#1a1a2e',      # Azul oscuro elegante
            'bg_secondary': '#16213e',    # Azul más oscuro
            'accent_1': '#0f4c75',        # Azul profesional
            'accent_2': '#3282b8',        # Azul claro
            'text_primary': '#ffffff',     # Blanco
            'text_secondary': '#bbe1fa',   # Azul muy claro
            'hover': '#1f4068',           # Azul hover
            'success': '#4ecdc4',         # Verde agua
            'warning': '#ff6b6b'          # Rojo coral
        }
        
        self.root.configure(bg=self.colors['bg_primary'])
        
        # Centrar ventana
        self.centrar_ventana()
        
        # Crear interfaz
        self.crear_interfaz()

    def centrar_ventana(self):
        """Centrar la ventana en la pantalla"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def crear_interfaz(self):
        """Crear la interfaz del menú principal"""
        
        # Canvas y scrollbar para permitir scroll
        canvas = tk.Canvas(self.root, bg=self.colors['bg_primary'], highlightthickness=0)
        
        # Scrollbar personalizada
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Vertical.TScrollbar", 
                       background=self.colors['accent_1'],
                       troughcolor=self.colors['bg_secondary'],
                       borderwidth=0,
                       arrowcolor=self.colors['text_secondary'])
        
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=canvas.yview, style="Vertical.TScrollbar")
        
        # Frame principal dentro del canvas
        main_frame = tk.Frame(canvas, bg=self.colors['bg_primary'])
        
        main_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=main_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Habilitar scroll con rueda del mouse
        def _on_mousewheel(event):
            try:
                canvas.yview_scroll(int(-1*(event.delta/120)), "units")
            except:
                pass
        main_frame.bind("<MouseWheel>", _on_mousewheel)
        canvas.bind("<MouseWheel>", _on_mousewheel)
        
        # Header con degradado visual
        header_frame = tk.Frame(main_frame, bg=self.colors['bg_secondary'], height=120)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        
        # Título principal con estilo moderno
        titulo = tk.Label(
            header_frame,
            text="⚗️ ECUACIONES DIFERENCIALES",
            font=("Segoe UI", 28, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary']
        )
        titulo.pack(pady=(25, 5))

        # Subtítulo elegante
        subtitulo = tk.Label(
            header_frame,
            text="Sistema Integrado de Modelos Matemáticos",
            font=("Segoe UI", 11),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_secondary']
        )
        subtitulo.pack(pady=(0, 20))
        
        # Padding interno para contenido
        padding_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        padding_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)

        # Frame para los botones de modelos
        modelos_frame = tk.Frame(padding_frame, bg='#34495e')
        modelos_frame.pack(fill=tk.BOTH, expand=True)

        # === MODELO 1: ENFRIAMIENTO DE NEWTON ===
        self.crear_boton_modelo(
            modelos_frame,
            titulo="🌡️  Modelo de Enfriamiento de Newton",
            descripcion="Analiza procesos de transferencia de calor y predice temperaturas en el tiempo.\n\n→  Calcular constante de enfriamiento k\n→  Predecir temperaturas futuras\n→  Calcular tiempos de enfriamiento\n→  Visualización gráfica en tiempo real",
            color_bg=self.colors['accent_2'],
            color_hover=self.colors['hover'],
            comando=self.abrir_enfriamiento,
            row=0
        )

        # === MODELO 2: DESINTEGRACIÓN RADIOACTIVA ===
        self.crear_boton_modelo(
            modelos_frame,
            titulo="☢️  Modelo de Desintegración Radioactiva",
            descripcion="Datación arqueológica y análisis de desintegración con múltiples isótopos.\n\n→  Calcular edad de muestras antiguas\n→  Predecir desintegración futura\n→  Soporte para múltiples isótopos\n→  Análisis con Carbono-14",
            color_bg=self.colors['success'],
            color_hover='#3ba99a',
            comando=self.abrir_radioactivo,
            row=1
        )

        # Separador elegante
        separator_frame = tk.Frame(padding_frame, bg=self.colors['accent_1'], height=2)
        separator_frame.pack(fill=tk.X, pady=25)

        # Información adicional con mejor diseño
        info_frame = tk.Frame(padding_frame, bg=self.colors['bg_secondary'], relief=tk.FLAT)
        info_frame.pack(fill=tk.X, pady=(0, 20))
        
        info_content = tk.Frame(info_frame, bg=self.colors['bg_secondary'])
        info_content.pack(padx=20, pady=15)
        
        info_titulo = tk.Label(
            info_content,
            text="✨ Características del Sistema",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            anchor='w'
        )
        info_titulo.pack(fill=tk.X, pady=(0, 8))

        info_text = tk.Label(
            info_content,
            text="•  Interfaz gráfica moderna e intuitiva\n•  Cálculos automáticos de alta precisión\n•  Visualización dinámica de resultados\n•  Exportación de datos a CSV\n•  Navegación fluida entre modelos",
            font=("Segoe UI", 9),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_secondary'],
            justify=tk.LEFT,
            anchor='w'
        )
        info_text.pack(fill=tk.X)

        # Botón de salir moderno
        btn_salir = tk.Button(
            padding_frame,
            text="✕  Salir",
            command=self.root.quit,
            bg=self.colors['warning'],
            fg='white',
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=30,
            pady=10,
            borderwidth=0,
            activebackground='#ff5252',
            activeforeground='white'
        )
        btn_salir.pack(pady=(10, 0))
        
        # Efectos hover para botón salir
        def on_enter_salir(e):
            btn_salir.config(bg='#ff5252')
        def on_leave_salir(e):
            btn_salir.config(bg=self.colors['warning'])
        
        btn_salir.bind("<Enter>", on_enter_salir)
        btn_salir.bind("<Leave>", on_leave_salir)

    def crear_boton_modelo(self, parent, titulo, descripcion, color_bg, color_hover, comando, row):
        """Crear un botón para un modelo específico con diseño moderno"""
        
        # Frame contenedor con efecto de elevación
        frame_contenedor = tk.Frame(
            parent,
            bg=self.colors['bg_secondary'],
            relief=tk.FLAT,
            borderwidth=0
        )
        frame_contenedor.grid(row=row, column=0, padx=0, pady=15, sticky='ew')
        parent.grid_columnconfigure(0, weight=1)

        # Borde izquierdo de color (acento visual)
        borde_izq = tk.Frame(frame_contenedor, bg=color_bg, width=6)
        borde_izq.pack(side=tk.LEFT, fill=tk.Y)

        # Frame interno con padding
        frame_interno = tk.Frame(frame_contenedor, bg=self.colors['bg_secondary'])
        frame_interno.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=3, pady=3)

        # Container para contenido
        content_frame = tk.Frame(frame_interno, bg=self.colors['bg_secondary'])
        content_frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=20)

        # Título del modelo con icono
        label_titulo = tk.Label(
            content_frame,
            text=titulo,
            font=("Segoe UI", 18, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            justify=tk.LEFT,
            anchor='w'
        )
        label_titulo.pack(fill=tk.X, pady=(0, 8))

        # Descripción con mejor formato
        label_desc = tk.Label(
            content_frame,
            text=descripcion,
            font=("Segoe UI", 10),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_secondary'],
            justify=tk.LEFT,
            anchor='w'
        )
        label_desc.pack(fill=tk.X, pady=(0, 15))

        # Botón de acción moderno
        btn_abrir = tk.Button(
            content_frame,
            text="▶  Abrir Modelo",
            command=comando,
            bg=color_bg,
            fg='white',
            font=("Segoe UI", 11, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=25,
            pady=10,
            borderwidth=0,
            activebackground=color_hover,
            activeforeground='white'
        )
        btn_abrir.pack(anchor='w')

        # Efectos hover suaves
        def on_enter(e):
            frame_contenedor.config(bg=self.colors['hover'])
            frame_interno.config(bg=self.colors['hover'])
            content_frame.config(bg=self.colors['hover'])
            label_titulo.config(bg=self.colors['hover'])
            label_desc.config(bg=self.colors['hover'])
            btn_abrir.config(bg=color_hover)

        def on_leave(e):
            frame_contenedor.config(bg=self.colors['bg_secondary'])
            frame_interno.config(bg=self.colors['bg_secondary'])
            content_frame.config(bg=self.colors['bg_secondary'])
            label_titulo.config(bg=self.colors['bg_secondary'])
            label_desc.config(bg=self.colors['bg_secondary'])
            btn_abrir.config(bg=color_bg)

        # Bind hover events
        for widget in [frame_contenedor, frame_interno, content_frame, label_titulo, label_desc]:
            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)
            widget.bind("<Button-1>", lambda e: comando())
        
        # Hover específico para el botón
        def on_btn_enter(e):
            btn_abrir.config(bg=color_hover)
        def on_btn_leave(e):
            btn_abrir.config(bg=color_bg)
        
        btn_abrir.bind("<Enter>", on_btn_enter)
        btn_abrir.bind("<Leave>", on_btn_leave)

    def abrir_enfriamiento(self):
        """Abrir el modelo de enfriamiento de Newton"""
        self.root.withdraw()  # Ocultar menú principal
        
        # Importar y abrir
        from interfaces.gui import ModeloNewtonGUI
        ventana = tk.Toplevel(self.root)
        app = ModeloNewtonGUI(ventana, volver_callback=lambda: self.volver_menu(ventana))
        
        # El botón "Volver al Menú" ahora está integrado en el header de la GUI
        # self.agregar_boton_menu(ventana, app)
        
        # Cuando se cierre, mostrar menú
        ventana.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_modelo(ventana))

    def abrir_radioactivo(self):
        """Abrir el modelo de desintegración radioactiva"""
        self.root.withdraw()  # Ocultar menú principal
        
        # Importar y abrir
        from interfaces.gui_radioactivo import DesintegracionRadioactivaGUI
        ventana = tk.Toplevel(self.root)
        app = DesintegracionRadioactivaGUI(ventana, volver_callback=lambda: self.volver_menu(ventana))
        
        # El botón "Volver al Menú" ahora está integrado en el header de la GUI
        # self.agregar_boton_menu(ventana, app)
        
        # Cuando se cierre, mostrar menú
        ventana.protocol("WM_DELETE_WINDOW", lambda: self.cerrar_modelo(ventana))

    def agregar_boton_menu(self, ventana, app):
        """Agregar botón moderno para volver al menú principal"""
        # Frame en la esquina inferior derecha
        btn_frame = tk.Frame(ventana, bg=self.colors['bg_secondary'], relief=tk.FLAT)
        btn_frame.place(relx=0.98, rely=0.97, anchor='se')
        
        btn_menu = tk.Button(
            btn_frame,
            text="←  Menú",
            command=lambda: self.volver_menu(ventana),
            bg=self.colors['accent_1'],
            fg='white',
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            borderwidth=0,
            padx=18,
            pady=6,
            activebackground=self.colors['accent_2'],
            activeforeground='white'
        )
        btn_menu.pack(padx=2, pady=2)
        
        # Efectos hover modernos
        def on_enter(e):
            btn_menu.config(bg=self.colors['accent_2'])
        def on_leave(e):
            btn_menu.config(bg=self.colors['accent_1'])
        
        btn_menu.bind("<Enter>", on_enter)
        btn_menu.bind("<Leave>", on_leave)

    def volver_menu(self, ventana):
        """Volver al menú principal"""
        ventana.destroy()
        self.root.deiconify()

    def cerrar_modelo(self, ventana):
        """Cerrar modelo y mostrar menú"""
        ventana.destroy()
        self.root.deiconify()


def main():
    """Función principal"""
    root = tk.Tk()
    app = MenuPrincipal(root)
    root.mainloop()


if __name__ == "__main__":
    main()
