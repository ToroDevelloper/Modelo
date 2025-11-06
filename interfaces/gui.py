"""
MODELO DE ENFRIAMIENTO DE NEWTON CON INTERFAZ GRÁFICA
======================================================

Aplicación con GUI para calcular la constante k automáticamente
usando ecuaciones diferenciales y datos experimentales.

Autor: Asistente IA
Fecha: 2025-10-28
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from scipy.optimize import least_squares
import pandas as pd
from modelos import modelo  # Importamos el nuevo módulo
from ayuda.sistema_ayuda import Tooltip, TutorialInteractivo, VentanaAyuda

class ModeloNewtonGUI:
    """
    Interfaz gráfica para el Modelo de Enfriamiento de Newton
    """

    def __init__(self, root, volver_callback=None):
        self.root = root
        self.volver_callback = volver_callback
        self.root.title("Modelo de Enfriamiento de Newton")
        self.root.geometry("1450x920")
        
        # Tema de colores moderno y profesional
        self.colors = {
            'bg_primary': '#f5f7fa',        # Gris muy claro
            'bg_secondary': '#ffffff',       # Blanco
            'bg_dark': '#1a1a2e',           # Azul oscuro
            'accent': '#3282b8',            # Azul profesional
            'accent_hover': '#0f4c75',      # Azul oscuro
            'success': '#27ae60',           # Verde
            'danger': '#e74c3c',            # Rojo
            'warning': '#f39c12',           # Naranja
            'info': '#3498db',              # Azul claro
            'text_primary': '#2c3e50',      # Gris oscuro
            'text_secondary': '#7f8c8d',    # Gris medio
            'border': '#dfe4ea'             # Gris borde
        }
        
        self.root.configure(bg=self.colors['bg_primary'])

        # Variables del modelo
        self.T_inicial = None
        self.T_ambiente = None
        self.k = None
        self.datos_experimentales = []

        # Configurar la interfaz
        self.crear_interfaz()
        
        # Mostrar tutorial si es la primera vez
        self.tutorial = TutorialInteractivo(self.root, "newton")
        self.root.after(500, self.tutorial.mostrar)

    def crear_interfaz(self):
        """Crear todos los elementos de la interfaz"""

        # Header moderno con gradiente visual
        header_frame = tk.Frame(self.root, bg=self.colors['bg_dark'], height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        # Título principal elegante
        titulo = tk.Label(
            header_frame, 
            text="🌡️  MODELO DE ENFRIAMIENTO DE NEWTON",
            font=("Segoe UI", 22, "bold"),
            bg=self.colors['bg_dark'],
            fg='white'
        )
        titulo.pack(side=tk.LEFT, padx=30, pady=20)
        
        # Subtítulo
        subtitulo = tk.Label(
            header_frame,
            text="dT/dt = -k(T - T_amb)",
            font=("Consolas", 12, "italic"),
            bg=self.colors['bg_dark'],
            fg='#bbe1fa'
        )
        subtitulo.pack(side=tk.LEFT, padx=10)
        
        # Frame para botones en el header (derecha)
        botones_header = tk.Frame(header_frame, bg=self.colors['bg_dark'])
        botones_header.pack(side=tk.RIGHT, padx=30, pady=20)
        
        # Botón Volver al Menú
        btn_menu = tk.Button(
            botones_header,
            text="🏠 Menú",
            command=self.volver_menu,
            bg='#95a5a6',
            fg='white',
            font=("Segoe UI", 10, "bold"),
            relief=tk.FLAT,
            padx=15,
            pady=8,
            cursor="hand2",
            activebackground='#7f8c8d',
            activeforeground='white'
        )
        btn_menu.pack(side=tk.LEFT, padx=(0, 10))
        Tooltip(btn_menu, "Volver al menú principal")
        
        # Botón de ayuda en el header
        btn_ayuda = tk.Button(
            botones_header,
            text="❓ Ayuda",
            command=self.mostrar_ayuda,
            bg='#f39c12',
            fg='white',
            font=("Segoe UI", 10, "bold"),
            relief=tk.FLAT,
            padx=15,
            pady=8,
            cursor="hand2",
            activebackground='#e67e22',
            activeforeground='white'
        )
        btn_ayuda.pack(side=tk.LEFT)
        Tooltip(btn_ayuda, "Abrir centro de ayuda completo\ncon guías, ejemplos y teoría")

        # Frame principal con dos columnas y mejor diseño
        main_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Columna izquierda con scrollbar (Controles)
        left_container = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 10))
        
        # Scrollbar personalizada
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Vertical.TScrollbar",
                       background=self.colors['accent'],
                       troughcolor=self.colors['bg_primary'],
                       borderwidth=0,
                       arrowcolor=self.colors['text_primary'])
        
        # Canvas y scrollbar para el frame izquierdo
        canvas = tk.Canvas(left_container, bg=self.colors['bg_primary'], width=400, highlightthickness=0)
        scrollbar = ttk.Scrollbar(left_container, orient="vertical", command=canvas.yview, style="Vertical.TScrollbar")
        left_frame = tk.Frame(canvas, bg=self.colors['bg_primary'])
        
        left_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=left_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Habilitar scroll con rueda del mouse
        def _on_mousewheel(event):
            try:
                canvas.yview_scroll(int(-1*(event.delta/120)), "units")
            except:
                pass
        left_frame.bind("<MouseWheel>", _on_mousewheel)
        canvas.bind("<MouseWheel>", _on_mousewheel)

        # Columna derecha (Gráfica) con borde elegante
        right_frame = tk.Frame(main_frame, bg=self.colors['bg_secondary'], relief=tk.FLAT, borderwidth=0)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # === SECCIÓN 1: PARÁMETROS INICIALES ===
        self.crear_seccion_parametros(left_frame)

        # === SECCIÓN 2: DATOS EXPERIMENTALES ===
        self.crear_seccion_datos(left_frame)

        # === SECCIÓN 3: RESULTADOS ===
        self.crear_seccion_resultados(left_frame)

        # === SECCIÓN 4: CONSULTAS AL MODELO ===
        self.crear_seccion_consultas(left_frame)

        # === SECCIÓN 5: GRÁFICA ===
        self.crear_seccion_grafica(right_frame)

    def crear_seccion_parametros(self, parent):
        """Crear sección de parámetros iniciales con diseño moderno"""
        frame = tk.LabelFrame(
            parent, 
            text="  📊 Parámetros Iniciales  ",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=1,
            labelanchor='n',
            padx=15,
            pady=15
        )
        frame.pack(fill=tk.X, pady=(0, 12))

        # Temperatura inicial
        tk.Label(
            frame, 
            text="Temperatura Inicial (°C)", 
            bg=self.colors['bg_secondary'], 
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10)
        ).grid(row=0, column=0, sticky=tk.W, pady=8)
        
        self.entrada_T_inicial = tk.Entry(
            frame, 
            width=18, 
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['accent']
        )
        self.entrada_T_inicial.grid(row=0, column=1, pady=8, padx=(10, 0), sticky=tk.EW)
        self.entrada_T_inicial.insert(0, "100")
        Tooltip(self.entrada_T_inicial, "Temperatura del objeto al inicio\nEjemplo: Café a 90°C")

        # Temperatura ambiente
        tk.Label(
            frame, 
            text="Temperatura Ambiente (°C)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10)
        ).grid(row=1, column=0, sticky=tk.W, pady=8)
        
        self.entrada_T_ambiente = tk.Entry(
            frame, 
            width=18, 
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['accent']
        )
        self.entrada_T_ambiente.grid(row=1, column=1, pady=8, padx=(10, 0), sticky=tk.EW)
        self.entrada_T_ambiente.insert(0, "20")
        Tooltip(self.entrada_T_ambiente, "Temperatura del entorno/habitación\nEjemplo: Habitación a 25°C")

        # Botón para establecer parámetros
        btn_establecer = tk.Button(
            frame,
            text="✓  Establecer Parámetros",
            command=self.establecer_parametros,
            bg=self.colors['accent'],
            fg='white',
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            activebackground=self.colors['accent_hover'],
            activeforeground='white'
        )
        btn_establecer.grid(row=2, column=0, columnspan=2, pady=(12, 0))
        
        # Configurar grid
        frame.grid_columnconfigure(1, weight=1)

    def crear_seccion_datos(self, parent):
        """Crear sección para agregar datos experimentales con diseño moderno"""
        frame = tk.LabelFrame(
            parent,
            text="  📝 Datos Experimentales  ",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=1,
            labelanchor='n',
            padx=15,
            pady=15
        )
        frame.pack(fill=tk.BOTH, expand=True, pady=(0, 12))

        # Entrada de tiempo
        tk.Label(
            frame, 
            text="Tiempo (segundos)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10)
        ).grid(row=0, column=0, sticky=tk.W, pady=8)
        
        self.entrada_tiempo = tk.Entry(
            frame, 
            width=18, 
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['accent']
        )
        self.entrada_tiempo.grid(row=0, column=1, pady=8, padx=(10, 0), sticky=tk.EW)

        # Entrada de temperatura
        tk.Label(
            frame, 
            text="Temperatura (°C)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10)
        ).grid(row=1, column=0, sticky=tk.W, pady=8)
        
        self.entrada_temperatura = tk.Entry(
            frame, 
            width=18, 
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['accent']
        )
        self.entrada_temperatura.grid(row=1, column=1, pady=8, padx=(10, 0), sticky=tk.EW)

        # Botón para agregar dato
        btn_agregar = tk.Button(
            frame,
            text="➕  Agregar Dato",
            command=self.agregar_dato,
            bg=self.colors['success'],
            fg='white',
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            activebackground='#229954',
            activeforeground='white'
        )
        btn_agregar.grid(row=2, column=0, columnspan=2, pady=(12, 8))
        
        frame.grid_columnconfigure(1, weight=1)

        # Lista de datos agregados
        tk.Label(
            frame, 
            text="Datos Registrados", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10, "bold")
        ).grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=(15, 8))

        # Treeview para mostrar datos con estilo moderno
        style = ttk.Style()
        style.configure("Treeview",
                       background=self.colors['bg_primary'],
                       foreground=self.colors['text_primary'],
                       fieldbackground=self.colors['bg_primary'],
                       font=("Segoe UI", 9))
        style.configure("Treeview.Heading",
                       background=self.colors['accent'],
                       foreground='white',
                       font=("Segoe UI", 9, "bold"))
        style.map('Treeview', background=[('selected', self.colors['accent'])])
        
        columns = ("Tiempo", "Temperatura")
        self.tree_datos = ttk.Treeview(frame, columns=columns, show="headings", height=6)
        self.tree_datos.heading("Tiempo", text="Tiempo (s)")
        self.tree_datos.heading("Temperatura", text="Temperatura (°C)")
        self.tree_datos.column("Tiempo", width=110, anchor='center')
        self.tree_datos.column("Temperatura", width=130, anchor='center')
        self.tree_datos.grid(row=4, column=0, columnspan=2, pady=(0, 5), sticky='ew')

        # Scrollbar para la lista
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.tree_datos.yview)
        self.tree_datos.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=4, column=2, sticky='ns')

        # Botones de acción modernos
        btn_frame = tk.Frame(frame, bg=self.colors['bg_secondary'])
        btn_frame.grid(row=5, column=0, columnspan=2, pady=(12, 0))

        btn_calcular = tk.Button(
            btn_frame,
            text="🔬  Calcular k",
            command=self.calcular_k,
            bg=self.colors['danger'],
            fg='white',
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=15,
            pady=8,
            width=14,
            activebackground='#c0392b',
            activeforeground='white'
        )
        btn_calcular.pack(side=tk.LEFT, padx=(0, 8))

        btn_limpiar = tk.Button(
            btn_frame,
            text="🗑️  Limpiar",
            command=self.limpiar_datos,
            bg=self.colors['text_secondary'],
            fg='white',
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=15,
            pady=8,
            width=14,
            activebackground='#95a5a6',
            activeforeground='white'
        )
        btn_limpiar.pack(side=tk.LEFT)

    def crear_seccion_resultados(self, parent):
        """Crear sección de resultados con diseño moderno"""
        frame = tk.LabelFrame(
            parent,
            text="  📈 Resultados del Análisis  ",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=1,
            labelanchor='n',
            padx=15,
            pady=15
        )
        frame.pack(fill=tk.X, pady=(0, 12))

        # Área de texto para resultados con mejor diseño
        self.texto_resultados = scrolledtext.ScrolledText(
            frame,
            width=35,
            height=8,
            font=("Consolas", 9),
            bg='#1a1a2e',
            fg='#bbe1fa',
            insertbackground='white',
            relief=tk.FLAT,
            borderwidth=0,
            padx=10,
            pady=10
        )
        self.texto_resultados.pack(fill=tk.BOTH, expand=True)

        # Botón para exportar
        btn_exportar = tk.Button(
            frame,
            text="💾  Exportar a CSV",
            command=self.exportar_resultados,
            bg=self.colors['info'],
            fg='white',
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            activebackground='#2980b9',
            activeforeground='white'
        )
        btn_exportar.pack(pady=(10, 0))

    def crear_seccion_consultas(self, parent):
        """Crear sección para que el usuario haga consultas al modelo con diseño moderno"""
        frame = tk.LabelFrame(
            parent,
            text="  🔍 Consultas al Modelo  ",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=1,
            labelanchor='n',
            padx=15,
            pady=15
        )
        frame.pack(fill=tk.X, pady=(0, 12))

        # --- Consulta de Tiempo para Temperatura ---
        tk.Label(
            frame, 
            text="Temperatura deseada (°C)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10)
        ).grid(row=0, column=0, sticky=tk.W, pady=8)
        
        self.entrada_temp_consulta = tk.Entry(
            frame, 
            width=12, 
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['warning']
        )
        self.entrada_temp_consulta.grid(row=0, column=1, pady=8, padx=(10, 8))
        
        btn_calc_tiempo = tk.Button(
            frame, 
            text="Calcular", 
            command=self.calcular_tiempo_para_temperatura,
            bg=self.colors['warning'], 
            fg='white', 
            font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT,
            padx=12,
            pady=6,
            cursor="hand2",
            activebackground='#e67e22',
            activeforeground='white'
        )
        btn_calc_tiempo.grid(row=0, column=2)

        # --- Consulta de Temperatura para Tiempo ---
        tk.Label(
            frame, 
            text="Tiempo futuro (s)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10)
        ).grid(row=1, column=0, sticky=tk.W, pady=8)
        
        self.entrada_tiempo_consulta = tk.Entry(
            frame, 
            width=12, 
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['warning']
        )
        self.entrada_tiempo_consulta.grid(row=1, column=1, pady=8, padx=(10, 8))
        
        btn_calc_temp = tk.Button(
            frame, 
            text="Calcular", 
            command=self.calcular_temperatura_para_tiempo,
            bg=self.colors['warning'], 
            fg='white', 
            font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT,
            padx=12,
            pady=6,
            cursor="hand2",
            activebackground='#e67e22',
            activeforeground='white'
        )
        btn_calc_temp.grid(row=1, column=2)

        # --- Resultado de la consulta ---
        result_frame = tk.Frame(frame, bg=self.colors['accent'], relief=tk.FLAT)
        result_frame.grid(row=2, column=0, columnspan=3, pady=(15, 0), sticky='ew')
        
        self.label_resultado_consulta = tk.Label(
            result_frame, 
            text="", 
            font=("Segoe UI", 10, "bold"),
            bg=self.colors['accent'], 
            fg='white', 
            justify=tk.LEFT,
            anchor='w',
            padx=15,
            pady=10
        )
        self.label_resultado_consulta.pack(fill=tk.BOTH)
        
        frame.grid_columnconfigure(0, weight=0)
        frame.grid_columnconfigure(1, weight=1)
        frame.grid_columnconfigure(2, weight=0)


    def crear_seccion_grafica(self, parent):
        """Crear sección de gráfica"""
        # Título de la gráfica
        tk.Label(
            parent,
            text="📊 Visualización del Modelo",
            font=("Segoe UI", 14, "bold"),
            bg='white',
            fg=self.colors['text_primary']
        ).pack(pady=10)

        # Crear figura de matplotlib con colores modernos
        self.fig = Figure(figsize=(8, 6), dpi=100, facecolor='white')
        self.ax = self.fig.add_subplot(111, facecolor='#f5f7fa')
        
        # Estilo moderno para los ejes
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.ax.spines['left'].set_color(self.colors['border'])
        self.ax.spines['bottom'].set_color(self.colors['border'])
        self.ax.tick_params(colors=self.colors['text_secondary'], labelsize=9)
        self.ax.grid(True, linestyle='--', alpha=0.3, color=self.colors['border'])

        # Canvas para la gráfica
        self.canvas = FigureCanvasTkAgg(self.fig, parent)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        # Inicializar gráfica vacía
        self.actualizar_grafica()

    def establecer_parametros(self):
        """Establecer los parámetros iniciales"""
        try:
            self.T_inicial = float(self.entrada_T_inicial.get())
            self.T_ambiente = float(self.entrada_T_ambiente.get())

            messagebox.showinfo(
                "Éxito",
                f"Parámetros establecidos:\n\nT inicial: {self.T_inicial}°C\nT ambiente: {self.T_ambiente}°C"
            )

            self.actualizar_grafica()

        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")

    def agregar_dato(self):
        """Agregar un dato experimental"""
        if self.T_inicial is None or self.T_ambiente is None:
            messagebox.showwarning("Advertencia", "Primero debe establecer los parámetros iniciales")
            return

        try:
            tiempo = float(self.entrada_tiempo.get())
            temperatura = float(self.entrada_temperatura.get())

            # Validar datos
            if tiempo < 0:
                messagebox.showerror("Error", "El tiempo debe ser positivo")
                return

            # Agregar dato
            self.datos_experimentales.append((tiempo, temperatura))

            # Actualizar tabla
            self.tree_datos.insert("", tk.END, values=(f"{tiempo:.2f}", f"{temperatura:.2f}"))

            # Limpiar entradas
            self.entrada_tiempo.delete(0, tk.END)
            self.entrada_temperatura.delete(0, tk.END)

            # Actualizar gráfica
            self.actualizar_grafica()

        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")

    def calcular_k(self):
        """Calcular la constante k usando ecuaciones diferenciales"""
        if not self.datos_experimentales:
            messagebox.showwarning("Advertencia", "Debe agregar al menos un dato experimental")
            return

        try:
            # Extraer datos
            tiempos = np.array([d[0] for d in self.datos_experimentales])
            temperaturas = np.array([d[1] for d in self.datos_experimentales])

            # Método de optimización usando la ecuación diferencial
            # dT/dt = -k(T - T_ambiente)
            # Solución: T(t) = T_ambiente + (T_inicial - T_ambiente) * exp(-k*t)

            def residuos(k):
                """Función de residuos para optimización"""
                T_teorica = self.T_ambiente + (self.T_inicial - self.T_ambiente) * np.exp(-k * tiempos)
                return temperaturas - T_teorica

            # Estimación inicial de k
            if len(self.datos_experimentales) >= 1:
                t1, T1 = self.datos_experimentales[0]
                ratio = (T1 - self.T_ambiente) / (self.T_inicial - self.T_ambiente)
                if ratio > 0:
                    k_inicial = abs(-np.log(ratio) / t1)
                else:
                    k_inicial = 0.1
            else:
                k_inicial = 0.1

            k_inicial = max(0.0001, min(k_inicial, 5.0))

            # Optimización
            resultado = least_squares(
                lambda k: residuos(k[0]),
                [k_inicial],
                bounds=([0.0001], [10])
            )

            self.k = resultado.x[0]

            # Mostrar resultados
            self.mostrar_resultados()

            # Actualizar gráfica
            self.actualizar_grafica()

            messagebox.showinfo("Éxito", f"Constante k calculada:\n\nk = {self.k:.6f} s⁻¹")

        except Exception as e:
            messagebox.showerror("Error", f"Error al calcular k:\n{str(e)}")

    def mostrar_resultados(self):
        """Mostrar resultados detallados"""
        self.texto_resultados.delete(1.0, tk.END)

        texto = "="*40 + "\n"
        texto += "  RESULTADOS DEL MODELO\n"
        texto += "="*40 + "\n\n"

        texto += f"T inicial:    {self.T_inicial:.2f}°C\n"
        texto += f"T ambiente:   {self.T_ambiente:.2f}°C\n"
        texto += f"Constante k:  {self.k:.6f} s⁻¹\n\n"

        # Ecuación diferencial
        texto += "Ecuación diferencial:\n"
        texto += "dT/dt = -k(T - T_amb)\n\n"

        texto += "Solución analítica:\n"
        texto += "T(t) = T_amb + (T_0 - T_amb)e^(-kt)\n\n"

        texto += "-"*40 + "\n"
        texto += "COMPARACIÓN DE DATOS\n"
        texto += "-"*40 + "\n"
        texto += f"{'t(s)':<8} {'T_exp':<10} {'T_teo':<10} {'Error'}\n"
        texto += "-"*40 + "\n"

        error_total = 0
        for t, T_exp in self.datos_experimentales:
            T_teo = modelo.predecir_temperatura(t, self.T_inicial, self.T_ambiente, self.k)
            error = abs(T_exp - T_teo)
            error_total += error
            texto += f"{t:<8.2f} {T_exp:<10.2f} {T_teo:<10.2f} {error:.3f}°C\n"

        if self.datos_experimentales:
            texto += "-"*40 + "\n"
            texto += f"Error promedio: {error_total/len(self.datos_experimentales):.3f}°C\n"

        self.texto_resultados.insert(1.0, texto)

    def predecir_temperatura(self, tiempo):
        """Predecir temperatura usando el modelo."""
        print(f"DEBUG - predecir_temperatura: tiempo={tiempo}, T_inicial={self.T_inicial}, T_ambiente={self.T_ambiente}, k={self.k}")
        resultado = modelo.predecir_temperatura(tiempo, self.T_inicial, self.T_ambiente, self.k)
        print(f"DEBUG - Resultado: {resultado}")
        return resultado

    def calcular_tiempo_para_temperatura(self):
        """Calcula el tiempo necesario para alcanzar una temperatura dada."""
        if self.k is None:
            messagebox.showwarning("Advertencia", "Primero debe calcular la constante 'k'.")
            return
        try:
            T_target = float(self.entrada_temp_consulta.get())
            
            tiempo = modelo.calcular_tiempo_para_temperatura(T_target, self.T_inicial, self.T_ambiente, self.k)

            if tiempo == float('inf'):
                self.label_resultado_consulta.config(text="El tiempo tiende a infinito para alcanzar T_ambiente.")
            else:
                self.label_resultado_consulta.config(text=f"Para {T_target}°C se necesitan {tiempo:.2f} segundos.")

        except ValueError as e:
            if "temperatura válida" in str(e).lower():
                 messagebox.showerror("Error", "Ingrese una temperatura válida.")
            else:
                 self.label_resultado_consulta.config(text=str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")

    def calcular_temperatura_para_tiempo(self):
        """Calcula la temperatura que se alcanzará en un tiempo futuro."""
        if self.k is None:
            messagebox.showwarning("Advertencia", "Primero debe calcular la constante 'k'.")
            return
        try:
            tiempo = float(self.entrada_tiempo_consulta.get())
            if tiempo < 0:
                self.label_resultado_consulta.config(text="El tiempo no puede ser negativo.")
                return

            temperatura = self.predecir_temperatura(tiempo)
            self.label_resultado_consulta.config(text=f"En {tiempo}s la temperatura será {temperatura:.2f}°C.")

        except ValueError:
            messagebox.showerror("Error", "Ingrese un tiempo válido.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")

    def actualizar_grafica(self):
        """Actualizar la gráfica"""
        self.ax.clear()
        
        # Reaplica el estilo moderno después de clear
        self.ax.set_facecolor('#f5f7fa')
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.ax.spines['left'].set_color(self.colors['border'])
        self.ax.spines['bottom'].set_color(self.colors['border'])
        self.ax.tick_params(colors=self.colors['text_secondary'], labelsize=9)
        self.ax.grid(True, linestyle='--', alpha=0.3, color=self.colors['border'])

        if self.T_inicial is not None and self.T_ambiente is not None:
            # Determinar rango de tiempo
            if self.datos_experimentales:
                t_max = max([d[0] for d in self.datos_experimentales]) * 1.5
            else:
                t_max = 30

            t_max = max(t_max, 10)  # Mínimo 10 segundos

            # Si tenemos k, graficar el modelo
            if self.k is not None:
                t_teoria = np.linspace(0, t_max, 200)
                T_teoria = [self.predecir_temperatura(t) for t in t_teoria]
                self.ax.plot(t_teoria, T_teoria, color=self.colors['accent'], linewidth=2.5, 
                           label='Modelo teórico', alpha=0.9)

            # Graficar puntos experimentales
            if self.datos_experimentales:
                t_exp = [d[0] for d in self.datos_experimentales]
                T_exp = [d[1] for d in self.datos_experimentales]
                self.ax.plot(t_exp, T_exp, 'o', color=self.colors['warning'], markersize=10, 
                           label='Datos experimentales', zorder=5, markeredgecolor='white', 
                           markeredgewidth=2)

            # Líneas de referencia
            self.ax.axhline(y=self.T_ambiente, color=self.colors['accent'], linestyle='--', alpha=0.7, 
                          label=f'T ambiente = {self.T_ambiente}°C', linewidth=1.5)
            self.ax.axhline(y=self.T_inicial, color=self.colors['warning'], linestyle='--', alpha=0.5,
                          label=f'T inicial = {self.T_inicial}°C', linewidth=1.5)

            # Configurar gráfica
            self.ax.set_xlabel('Tiempo (segundos)', fontsize=10, color=self.colors['text_secondary'])
            self.ax.set_ylabel('Temperatura (°C)', fontsize=10, color=self.colors['text_secondary'])

            titulo = 'Ley de Enfriamiento de Newton'
            if self.k:
                titulo += f'\nk = {self.k:.6f} s⁻¹'
            self.ax.set_title(titulo, fontsize=12, fontweight='bold', color=self.colors['text_primary'], pad=15)

            legend = self.ax.legend(loc='best', fontsize=9, frameon=True, fancybox=False, 
                                   shadow=False, framealpha=0.95)
            legend.get_frame().set_facecolor('white')
            legend.get_frame().set_edgecolor(self.colors['border'])

        else:
            self.ax.text(0.5, 0.5, 'Configure los parámetros iniciales',
                        ha='center', va='center', fontsize=12, transform=self.ax.transAxes,
                        color=self.colors['text_secondary'])

        self.fig.tight_layout()
        self.canvas.draw()

    def limpiar_datos(self):
        """Limpiar todos los datos"""
        respuesta = messagebox.askyesno(
            "Confirmar",
            "¿Está seguro de que desea limpiar todos los datos?"
        )

        if respuesta:
            self.datos_experimentales = []
            self.k = None

            # Limpiar tabla
            for item in self.tree_datos.get_children():
                self.tree_datos.delete(item)

            # Limpiar resultados
            self.texto_resultados.delete(1.0, tk.END)
            self.label_resultado_consulta.config(text="")

            # Actualizar gráfica
            self.actualizar_grafica()

    def exportar_resultados(self):
        """Exportar resultados a CSV"""
        if not self.datos_experimentales or self.k is None:
            messagebox.showwarning("Advertencia", "No hay resultados para exportar")
            return

        try:
            # Crear DataFrame con datos experimentales
            df_exp = pd.DataFrame(self.datos_experimentales, columns=['Tiempo_s', 'Temperatura_Experimental_C'])
            df_exp['Temperatura_Teorica_C'] = df_exp['Tiempo_s'].apply(self.predecir_temperatura)
            df_exp['Error_C'] = abs(df_exp['Temperatura_Experimental_C'] - df_exp['Temperatura_Teorica_C'])

            # Guardar
            archivo = f'resultados_newton_k_{self.k:.6f}.csv'
            df_exp.to_csv(archivo, index=False)

            messagebox.showinfo("Éxito", f"Resultados exportados a:\n{archivo}")

        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar:\n{str(e)}")
    
    def mostrar_ayuda(self):
        """Mostrar ventana de ayuda completa"""
        ayuda = VentanaAyuda(self.root, "newton")
        ayuda.mostrar()
    
    def volver_menu(self):
        """Volver al menú principal"""
        if self.volver_callback:
            self.volver_callback()
        else:
            self.root.destroy()


def main():
    """Función principal para ejecutar la aplicación"""
    root = tk.Tk()
    app = ModeloNewtonGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()