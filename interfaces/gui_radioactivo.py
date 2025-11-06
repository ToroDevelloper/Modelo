"""
MODELO DE DESINTEGRACIÓN RADIOACTIVA CON INTERFAZ GRÁFICA
==========================================================

Aplicación con GUI para resolver problemas de desintegración radioactiva,
especialmente para datación con Carbono-14.

Ecuación: dN/dt = -λN
Solución: N(t) = N₀ * e^(-λt)

Autor: Asistente IA
Fecha: 2025-11-06
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from modelos import modelo_radioactivo as mr
from ayuda.sistema_ayuda import Tooltip, TutorialInteractivo, VentanaAyuda

class DesintegracionRadioactivaGUI:
    """
    Interfaz gráfica para el Modelo de Desintegración Radioactiva
    """

    def __init__(self, root, volver_callback=None):
        self.root = root
        self.volver_callback = volver_callback
        self.root.title("Modelo de Desintegración Radioactiva - Datación")
        self.root.geometry("1400x900")
        
        # Paleta de colores moderna
        self.colors = {
            'bg_primary': '#1a1a2e',      # Azul oscuro
            'bg_secondary': '#f5f7fa',    # Gris muy claro
            'accent': '#9b59b6',          # Púrpura (tema radioactivo)
            'accent_light': '#bb8fce',    # Púrpura claro
            'primary': '#3282b8',         # Azul profesional
            'success': '#27ae60',         # Verde
            'warning': '#f39c12',         # Naranja
            'danger': '#e74c3c',          # Rojo
            'text_primary': '#2c3e50',    # Texto oscuro
            'text_secondary': '#7f8c8d',  # Texto gris
            'border': '#dde2e8',          # Borde suave
            'white': '#ffffff'
        }
        
        self.root.configure(bg=self.colors['white'])

        # Variables del modelo
        self.vida_media = None
        self.lambd = None
        self.isotopo_seleccionado = None

        # Configurar la interfaz
        self.crear_interfaz()
        
        # Mostrar tutorial si es la primera vez
        self.tutorial = TutorialInteractivo(self.root, "radioactivo")
        self.root.after(500, self.tutorial.mostrar)

    def crear_interfaz(self):
        """Crear todos los elementos de la interfaz"""

        # Título principal con diseño moderno
        header_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        header_frame.pack(fill=tk.X)
        
        # Frame interno para centrar contenido
        header_inner = tk.Frame(header_frame, bg=self.colors['bg_primary'])
        header_inner.pack(fill=tk.X)
        
        tk.Label(
            header_inner, 
            text="☢️  MODELO DE DESINTEGRACIÓN RADIOACTIVA",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['bg_primary'],
            fg=self.colors['white']
        ).pack(pady=(18, 5))
        
        tk.Label(
            header_inner,
            text="N(t) = N₀ · e⁻ᵏᵗ  |  Datación por Carbono-14",
            font=("Segoe UI", 10),
            bg=self.colors['bg_primary'],
            fg=self.colors['accent_light']
        ).pack(pady=(0, 15))
        
        # Botón Volver al Menú en el header
        btn_menu = tk.Button(
            header_frame,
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
        btn_menu.place(relx=0.88, rely=0.5, anchor='center')
        Tooltip(btn_menu, "Volver al menú principal")
        
        # Botón de ayuda en el header
        btn_ayuda = tk.Button(
            header_frame,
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
        btn_ayuda.place(relx=0.95, rely=0.5, anchor='center')
        Tooltip(btn_ayuda, "Abrir centro de ayuda completo\ncon guías, ejemplos y teoría")

        # Frame principal con dos columnas
        main_frame = tk.Frame(self.root, bg=self.colors['white'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Columna izquierda con scrollbar (Controles)
        left_container = tk.Frame(main_frame, bg=self.colors['white'])
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 10))
        
        # Canvas y scrollbar para el frame izquierdo
        canvas = tk.Canvas(left_container, bg=self.colors['white'], width=400, highlightthickness=0)
        
        # Estilo moderno para scrollbar
        try:
            style = ttk.Style()
            style.theme_use('clam')
            style.configure("Radioactivo.Vertical.TScrollbar", 
                           background=self.colors['bg_secondary'],
                           troughcolor=self.colors['white'],
                           bordercolor=self.colors['border'],
                           arrowcolor=self.colors['text_secondary'])
        except:
            pass  # Si ya está configurado, continuar
        
        scrollbar = ttk.Scrollbar(left_container, orient="vertical", command=canvas.yview)
        left_frame = tk.Frame(canvas, bg=self.colors['white'])
        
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

        # Columna derecha (Gráfica)
        right_frame = tk.Frame(main_frame, bg=self.colors['white'])
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))

        # === SECCIÓN 1: SELECCIÓN DE ISÓTOPO ===
        self.crear_seccion_isotopo(left_frame)

        # === SECCIÓN 2: CONSULTAS ===
        self.crear_seccion_consultas(left_frame)

        # === SECCIÓN 3: RESULTADOS ===
        self.crear_seccion_resultados(left_frame)

        # === SECCIÓN 4: INFORMACIÓN ===
        self.crear_seccion_info(left_frame)

        # === SECCIÓN 5: GRÁFICA ===
        self.crear_seccion_grafica(right_frame)

    def crear_seccion_isotopo(self, parent):
        """Crear sección de selección de isótopo"""
        frame = tk.LabelFrame(
            parent, 
            text="☢️  Selección de Isótopo",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=1,
            labelanchor='n',
            padx=15,
            pady=15
        )
        frame.pack(fill=tk.X, pady=(0, 10))

        # Contenedor interno
        inner = tk.Frame(frame, bg=self.colors['bg_secondary'])
        inner.pack(fill=tk.BOTH, expand=True)

        # Selector de isótopo
        tk.Label(
            inner, 
            text="Isótopo radioactivo", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10)
        ).grid(row=0, column=0, sticky=tk.W, pady=8)
        
        self.combo_isotopo = ttk.Combobox(
            inner,
            values=list(mr.VIDAS_MEDIAS.keys()),
            state="readonly",
            width=18,
            font=("Segoe UI", 10)
        )
        self.combo_isotopo.grid(row=0, column=1, pady=8, padx=(10, 0), sticky='ew')
        self.combo_isotopo.set("Carbono-14")
        self.combo_isotopo.bind("<<ComboboxSelected>>", self.seleccionar_isotopo)
        Tooltip(self.combo_isotopo, "Selecciona el isótopo a usar\nC-14: para datación arqueológica\nU-238: para rocas antiguas")

        # Vida media (editable por si quiere usar otro valor)
        tk.Label(
            inner, 
            text="Vida media (años)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10)
        ).grid(row=1, column=0, sticky=tk.W, pady=8)
        
        self.entrada_vida_media = tk.Entry(
            inner, 
            width=20, 
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['accent']
        )
        self.entrada_vida_media.grid(row=1, column=1, pady=8, padx=(10, 0), sticky='ew')
        self.entrada_vida_media.insert(0, "5730")
        Tooltip(self.entrada_vida_media, "Tiempo para que se desintegre el 50%\nC-14: 5,730 años | U-238: 4.468 mil millones años")

        # Botón para establecer parámetros
        btn_establecer = tk.Button(
            inner,
            text="✓ Establecer Isótopo",
            command=self.establecer_isotopo,
            bg=self.colors['accent'],
            fg='white',
            font=("Segoe UI", 10, "bold"),
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor="hand2",
            activebackground='#8e44ad',
            activeforeground='white'
        )
        btn_establecer.grid(row=2, column=0, columnspan=2, pady=(15, 10))

        # Label de información
        self.label_lambda = tk.Label(
            inner,
            text="Seleccione un isótopo",
            bg=self.colors['accent'],
            fg='white',
            font=("Segoe UI", 9),
            padx=10,
            pady=6,
            relief=tk.FLAT
        )
        self.label_lambda.grid(row=3, column=0, columnspan=2, pady=(5, 0), sticky='ew')
        
        inner.grid_columnconfigure(1, weight=1)

    def crear_seccion_consultas(self, parent):
        """Crear sección para consultas"""
        frame = tk.LabelFrame(
            parent,
            text="🔍  Consultas y Cálculos",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=1,
            labelanchor='n',
            padx=15,
            pady=15
        )
        frame.pack(fill=tk.X, pady=(0, 10))

        # Contenedor interno
        inner = tk.Frame(frame, bg=self.colors['bg_secondary'])
        inner.pack(fill=tk.BOTH, expand=True)

        # --- Consulta 1: Calcular edad desde porcentaje ---
        tk.Label(
            inner,
            text="1️⃣ Calcular edad desde porcentaje restante",
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=0, columnspan=3, sticky=tk.W, pady=(0, 8))

        tk.Label(
            inner, 
            text="Porcentaje (%)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 9)
        ).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.entrada_porcentaje = tk.Entry(
            inner, 
            width=12, 
            font=("Segoe UI", 9),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['danger']
        )
        self.entrada_porcentaje.grid(row=1, column=1, pady=5, padx=(10, 5))
        self.entrada_porcentaje.insert(0, "65")
        
        btn_calc_edad = tk.Button(
            inner, 
            text="Calcular", 
            command=self.calcular_edad_desde_porcentaje,
            bg=self.colors['danger'], 
            fg='white', 
            font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT,
            padx=12,
            pady=6,
            cursor="hand2",
            activebackground='#c0392b',
            activeforeground='white'
        )
        btn_calc_edad.grid(row=1, column=2, padx=(0, 0))

        # Separador
        ttk.Separator(inner, orient='horizontal').grid(row=2, column=0, columnspan=3, sticky='ew', pady=12)

        # --- Consulta 2: Calcular porcentaje restante ---
        tk.Label(
            inner,
            text="2️⃣ Calcular porcentaje restante",
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10, "bold")
        ).grid(row=3, column=0, columnspan=3, sticky=tk.W, pady=(0, 8))

        tk.Label(
            inner, 
            text="Tiempo (años)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 9)
        ).grid(row=4, column=0, sticky=tk.W, pady=5)
        
        self.entrada_tiempo = tk.Entry(
            inner, 
            width=12, 
            font=("Segoe UI", 9),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['primary']
        )
        self.entrada_tiempo.grid(row=4, column=1, pady=5, padx=(10, 5))
        
        btn_calc_porcentaje = tk.Button(
            inner, 
            text="Calcular", 
            command=self.calcular_porcentaje_desde_tiempo,
            bg=self.colors['primary'], 
            fg='white', 
            font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT,
            padx=12,
            pady=6,
            cursor="hand2",
            activebackground='#2471a3',
            activeforeground='white'
        )
        btn_calc_porcentaje.grid(row=4, column=2, padx=(0, 0))

        # Separador
        ttk.Separator(inner, orient='horizontal').grid(row=5, column=0, columnspan=3, sticky='ew', pady=12)

        # --- Consulta 3: Calcular cantidad restante ---
        tk.Label(
            inner,
            text="3️⃣ Calcular cantidad restante",
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 10, "bold")
        ).grid(row=6, column=0, columnspan=3, sticky=tk.W, pady=(0, 8))

        tk.Label(
            inner, 
            text="Cantidad inicial", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 9)
        ).grid(row=7, column=0, sticky=tk.W, pady=5)
        
        self.entrada_cantidad_inicial = tk.Entry(
            inner, 
            width=12, 
            font=("Segoe UI", 9),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['success']
        )
        self.entrada_cantidad_inicial.grid(row=7, column=1, pady=5, padx=(10, 5))
        self.entrada_cantidad_inicial.insert(0, "100")

        tk.Label(
            inner, 
            text="Tiempo (años)", 
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            font=("Segoe UI", 9)
        ).grid(row=8, column=0, sticky=tk.W, pady=5)
        
        self.entrada_tiempo2 = tk.Entry(
            inner, 
            width=12, 
            font=("Segoe UI", 9),
            relief=tk.FLAT,
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.colors['border'],
            highlightcolor=self.colors['success']
        )
        self.entrada_tiempo2.grid(row=8, column=1, pady=5, padx=(10, 5))
        
        btn_calc_cantidad = tk.Button(
            inner, 
            text="Calcular", 
            command=self.calcular_cantidad_restante,
            bg=self.colors['success'], 
            fg='white', 
            font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT,
            padx=12,
            pady=6,
            cursor="hand2",
            activebackground='#229954',
            activeforeground='white'
        )
        btn_calc_cantidad.grid(row=8, column=2, padx=(0, 0))

        # Botón limpiar
        btn_limpiar = tk.Button(
            inner,
            text="🗑️  Limpiar Resultados",
            command=self.limpiar_resultados,
            bg=self.colors['text_secondary'],
            fg='white',
            font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT,
            padx=15,
            pady=8,
            cursor="hand2",
            activebackground='#636e72',
            activeforeground='white'
        )
        btn_limpiar.grid(row=9, column=0, columnspan=3, pady=(15, 0))
        
        inner.grid_columnconfigure(1, weight=1)

    def crear_seccion_resultados(self, parent):
        """Crear sección de resultados"""
        frame = tk.LabelFrame(
            parent,
            text="📊  Resultados",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=1,
            labelanchor='n',
            padx=15,
            pady=15
        )
        frame.pack(fill=tk.X, pady=(0, 10))

        # Área de texto para resultados
        self.texto_resultados = scrolledtext.ScrolledText(
            frame,
            width=35,
            height=10,
            font=("Consolas", 9),
            bg='#1a1a2e',
            fg='#ecf0f1'
        )
        self.texto_resultados.pack(fill=tk.BOTH, expand=True)

    def crear_seccion_info(self, parent):
        """Crear sección de información"""
        frame = tk.LabelFrame(
            parent,
            text="ℹ️  Información",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            borderwidth=1,
            labelanchor='n',
            padx=15,
            pady=15
        )
        frame.pack(fill=tk.X, pady=(0, 10))

        info_text = """
📐 ECUACIÓN DIFERENCIAL:
   dN/dt = -λN

📊 SOLUCIÓN ANALÍTICA:
   N(t) = N₀ × e⁻ᵏᵗ

🔬 VIDA MEDIA (T₁/₂):
   λ = ln(2) / T₁/₂

📈 PORCENTAJE:
   P(t) = 100 × e⁻ᵏᵗ

🕐 EDAD:
   t = -ln(P/100) / λ
        """

        tk.Label(
            frame,
            text=info_text,
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_secondary'],
            font=("Consolas", 9),
            justify=tk.LEFT
        ).pack()

    def crear_seccion_grafica(self, parent):
        """Crear sección de gráfica"""
        # Título de la gráfica
        tk.Label(
            parent,
            text="📉 Curva de Desintegración Radioactiva",
            font=("Segoe UI", 14, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text_primary']
        ).pack(pady=10)

        # Crear figura de matplotlib con colores modernos
        self.fig = Figure(figsize=(8, 6), dpi=100, facecolor=self.colors['white'])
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

    def seleccionar_isotopo(self, event=None):
        """Cuando se selecciona un isótopo del combo"""
        isotopo = self.combo_isotopo.get()
        vida_media = mr.obtener_vida_media_isotopo(isotopo)
        if vida_media:
            self.entrada_vida_media.delete(0, tk.END)
            self.entrada_vida_media.insert(0, str(vida_media))

    def establecer_isotopo(self):
        """Establecer el isótopo y calcular λ"""
        try:
            self.isotopo_seleccionado = self.combo_isotopo.get()
            self.vida_media = float(self.entrada_vida_media.get())
            self.lambd = mr.calcular_lambda(self.vida_media)

            self.label_lambda.config(
                text=f"λ = {self.lambd:.6e} años⁻¹\nT₁/₂ = {self.vida_media} años"
            )

            messagebox.showinfo(
                "Éxito",
                f"Isótopo establecido:\n\n{self.isotopo_seleccionado}\nVida media: {self.vida_media} años\nλ = {self.lambd:.6e} años⁻¹"
            )

            self.actualizar_grafica()

        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese un valor numérico válido para la vida media")

    def calcular_edad_desde_porcentaje(self):
        """Calcular la edad/tiempo transcurrido desde el porcentaje restante"""
        if self.lambd is None:
            messagebox.showwarning("Advertencia", "Primero debe establecer el isótopo")
            return

        try:
            porcentaje = float(self.entrada_porcentaje.get())
            
            tiempo = mr.calcular_tiempo_desde_porcentaje(porcentaje, self.lambd)
            vidas_medias = mr.calcular_vidas_medias_transcurridas(tiempo, self.vida_media)

            # Mostrar resultados
            texto = "="*40 + "\n"
            texto += "  CÁLCULO DE EDAD\n"
            texto += "="*40 + "\n\n"
            texto += f"Isótopo: {self.isotopo_seleccionado}\n"
            texto += f"Vida media: {self.vida_media} años\n"
            texto += f"λ = {self.lambd:.6e} años⁻¹\n\n"
            texto += "-"*40 + "\n"
            texto += f"Porcentaje restante: {porcentaje}%\n"
            texto += "-"*40 + "\n\n"
            texto += f"⏰ EDAD CALCULADA:\n"
            texto += f"   {tiempo:.2f} años\n\n"
            texto += f"📊 Equivalente a:\n"
            texto += f"   {vidas_medias:.4f} vidas medias\n"
            texto += f"   {tiempo/1000:.2f} milenios\n"
            
            if tiempo >= 1000000:
                texto += f"   {tiempo/1000000:.2f} millones de años\n"

            self.texto_resultados.delete(1.0, tk.END)
            self.texto_resultados.insert(1.0, texto)

            self.actualizar_grafica(marcar_punto=(tiempo, porcentaje))

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def calcular_porcentaje_desde_tiempo(self):
        """Calcular porcentaje restante dado el tiempo"""
        if self.lambd is None:
            messagebox.showwarning("Advertencia", "Primero debe establecer el isótopo")
            return

        try:
            tiempo = float(self.entrada_tiempo.get())
            
            porcentaje = mr.calcular_porcentaje_restante(self.lambd, tiempo)
            vidas_medias = mr.calcular_vidas_medias_transcurridas(tiempo, self.vida_media)

            # Mostrar resultados
            texto = "="*40 + "\n"
            texto += "  CÁLCULO DE PORCENTAJE\n"
            texto += "="*40 + "\n\n"
            texto += f"Isótopo: {self.isotopo_seleccionado}\n"
            texto += f"Vida media: {self.vida_media} años\n"
            texto += f"λ = {self.lambd:.6e} años⁻¹\n\n"
            texto += "-"*40 + "\n"
            texto += f"Tiempo transcurrido: {tiempo} años\n"
            texto += f"Vidas medias: {vidas_medias:.4f}\n"
            texto += "-"*40 + "\n\n"
            texto += f"📊 PORCENTAJE RESTANTE:\n"
            texto += f"   {porcentaje:.4f}%\n\n"
            texto += f"💀 DESINTEGRADO:\n"
            texto += f"   {100 - porcentaje:.4f}%\n"

            self.texto_resultados.delete(1.0, tk.END)
            self.texto_resultados.insert(1.0, texto)

            self.actualizar_grafica(marcar_punto=(tiempo, porcentaje))

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def calcular_cantidad_restante(self):
        """Calcular cantidad restante dado el tiempo y cantidad inicial"""
        if self.lambd is None:
            messagebox.showwarning("Advertencia", "Primero debe establecer el isótopo")
            return

        try:
            N0 = float(self.entrada_cantidad_inicial.get())
            tiempo = float(self.entrada_tiempo2.get())
            
            N_restante = mr.calcular_cantidad_restante(N0, self.lambd, tiempo)
            porcentaje = (N_restante / N0) * 100
            vidas_medias = mr.calcular_vidas_medias_transcurridas(tiempo, self.vida_media)

            # Mostrar resultados
            texto = "="*40 + "\n"
            texto += "  CÁLCULO DE CANTIDAD\n"
            texto += "="*40 + "\n\n"
            texto += f"Isótopo: {self.isotopo_seleccionado}\n"
            texto += f"Vida media: {self.vida_media} años\n"
            texto += f"λ = {self.lambd:.6e} años⁻¹\n\n"
            texto += "-"*40 + "\n"
            texto += f"Cantidad inicial: {N0}\n"
            texto += f"Tiempo transcurrido: {tiempo} años\n"
            texto += f"Vidas medias: {vidas_medias:.4f}\n"
            texto += "-"*40 + "\n\n"
            texto += f"📊 CANTIDAD RESTANTE:\n"
            texto += f"   {N_restante:.6f}\n"
            texto += f"   ({porcentaje:.4f}%)\n\n"
            texto += f"💀 CANTIDAD DESINTEGRADA:\n"
            texto += f"   {N0 - N_restante:.6f}\n"
            texto += f"   ({100 - porcentaje:.4f}%)\n"

            self.texto_resultados.delete(1.0, tk.END)
            self.texto_resultados.insert(1.0, texto)

            self.actualizar_grafica(marcar_punto=(tiempo, porcentaje))

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def actualizar_grafica(self, marcar_punto=None):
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

        if self.vida_media is not None and self.lambd is not None:
            # Rango de tiempo: 0 hasta 5 vidas medias
            t_max = self.vida_media * 5
            tiempos = np.linspace(0, t_max, 1000)
            
            # Calcular porcentaje restante
            porcentajes = mr.calcular_porcentaje_restante(self.lambd, tiempos)
            
            # Graficar curva
            self.ax.plot(tiempos, porcentajes, color=self.colors['accent'], linewidth=2.5, 
                        label='Desintegración', alpha=0.9)
            
            # Línea de 50% (una vida media)
            self.ax.axhline(y=50, color=self.colors['warning'], linestyle='--', alpha=0.7, 
                          label=f'50% (1 vida media)', linewidth=1.5)
            self.ax.axvline(x=self.vida_media, color=self.colors['warning'], linestyle='--', 
                          alpha=0.5, linewidth=1.5)
            
            # Marcar punto si se proporciona
            if marcar_punto:
                t_punto, p_punto = marcar_punto
                self.ax.plot(t_punto, p_punto, 'o', color=self.colors['danger'], markersize=12, 
                           label=f'Punto calculado', zorder=5, markeredgecolor='white', 
                           markeredgewidth=2)
                self.ax.text(t_punto, p_punto + 5, f'  ({t_punto:.1f}, {p_punto:.2f}%)', 
                           fontsize=9, ha='left', color=self.colors['text_primary'])
            
            # Configurar gráfica
            self.ax.set_xlabel('Tiempo (años)', fontsize=10, color=self.colors['text_secondary'])
            self.ax.set_ylabel('Porcentaje restante (%)', fontsize=10, color=self.colors['text_secondary'])
            
            titulo = f'Desintegración de {self.isotopo_seleccionado}'
            titulo += f'\nVida media = {self.vida_media} años'
            self.ax.set_title(titulo, fontsize=12, fontweight='bold', 
                            color=self.colors['text_primary'], pad=15)
            
            legend = self.ax.legend(loc='best', fontsize=9, frameon=True, fancybox=False, 
                                   shadow=False, framealpha=0.95)
            legend.get_frame().set_facecolor('white')
            legend.get_frame().set_edgecolor(self.colors['border'])
            
            self.ax.set_ylim(-5, 105)
            
        else:
            self.ax.text(0.5, 0.5, 'Establezca un isótopo\npara ver la gráfica',
                        ha='center', va='center', fontsize=12, transform=self.ax.transAxes,
                        color=self.colors['text_secondary'])
        
        self.fig.tight_layout()
        self.canvas.draw()

    def limpiar_resultados(self):
        """Limpiar el área de resultados"""
        self.texto_resultados.delete(1.0, tk.END)
        self.actualizar_grafica()
    
    def mostrar_ayuda(self):
        """Mostrar ventana de ayuda completa"""
        ayuda = VentanaAyuda(self.root, "radioactivo")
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
    app = DesintegracionRadioactivaGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
