"""
SISTEMA DE AYUDA Y TUTORIALES
==============================

Módulo centralizado para gestionar ayuda, tooltips y tutoriales
para los modelos de ecuaciones diferenciales.

Autor: Asistente IA
Fecha: 2025-11-06
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

class Tooltip:
    """
    Clase para crear tooltips (mensajes emergentes) al pasar el mouse
    """
    def __init__(self, widget, text, delay=500):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tooltip_window = None
        self.id_after = None
        
        self.widget.bind("<Enter>", self.on_enter)
        self.widget.bind("<Leave>", self.on_leave)
    
    def on_enter(self, event=None):
        """Mostrar tooltip después de un delay"""
        self.id_after = self.widget.after(self.delay, self.show_tooltip)
    
    def on_leave(self, event=None):
        """Ocultar tooltip"""
        if self.id_after:
            self.widget.after_cancel(self.id_after)
            self.id_after = None
        self.hide_tooltip()
    
    def show_tooltip(self):
        """Crear y mostrar la ventana del tooltip"""
        if self.tooltip_window:
            return
        
        # Obtener posición del widget
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5
        
        # Crear ventana toplevel sin decoraciones
        self.tooltip_window = tk.Toplevel(self.widget)
        self.tooltip_window.wm_overrideredirect(True)
        self.tooltip_window.wm_geometry(f"+{x}+{y}")
        
        # Estilo del tooltip
        frame = tk.Frame(self.tooltip_window, background="#2c3e50", relief=tk.SOLID, borderwidth=1)
        frame.pack()
        
        label = tk.Label(
            frame,
            text=self.text,
            justify=tk.LEFT,
            background="#2c3e50",
            foreground="white",
            font=("Segoe UI", 9),
            padx=10,
            pady=5
        )
        label.pack()
    
    def hide_tooltip(self):
        """Destruir la ventana del tooltip"""
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None


class TutorialInteractivo:
    """
    Tutorial paso a paso que se muestra la primera vez
    """
    def __init__(self, root, modelo_tipo="newton"):
        self.root = root
        self.modelo_tipo = modelo_tipo
        self.paso_actual = 0
        self.ventana = None
        
        # Definir pasos del tutorial según el modelo
        if modelo_tipo == "newton":
            self.pasos = [
                {
                    "titulo": "¡Bienvenido al Modelo de Enfriamiento de Newton! 🌡️",
                    "texto": "Este tutorial te guiará paso a paso para usar la aplicación.\n\n"
                            "Aprenderás a:\n"
                            "• Establecer parámetros iniciales\n"
                            "• Agregar datos experimentales\n"
                            "• Calcular la constante k\n"
                            "• Hacer predicciones\n"
                            "• Visualizar resultados\n\n"
                            "¿Deseas continuar con el tutorial?",
                    "imagen": "🎓"
                },
                {
                    "titulo": "Paso 1: Parámetros Iniciales 📝",
                    "texto": "Primero debes establecer:\n\n"
                            "• Temperatura inicial (T₀): La temperatura del objeto al inicio\n"
                            "• Temperatura ambiente (T_amb): La temperatura del entorno\n\n"
                            "Ejemplo: Un café a 90°C en una habitación a 25°C\n\n"
                            "Haz clic en '✓ Establecer Parámetros' cuando ingreses los valores.",
                    "imagen": "🌡️"
                },
                {
                    "titulo": "Paso 2: Datos Experimentales 📊",
                    "texto": "Ahora agrega mediciones de temperatura en diferentes tiempos:\n\n"
                            "• Tiempo (segundos): Cuando tomaste la medición\n"
                            "• Temperatura (°C): La temperatura medida\n\n"
                            "Ejemplo:\n"
                            "  t=0s → T=90°C\n"
                            "  t=300s → T=70°C\n"
                            "  t=600s → T=55°C\n\n"
                            "Necesitas al menos 2 mediciones.",
                    "imagen": "📈"
                },
                {
                    "titulo": "Paso 3: Calcular k ⚡",
                    "texto": "Una vez que tengas tus datos:\n\n"
                            "1. Haz clic en '⚡ Calcular k'\n"
                            "2. El sistema ajustará el modelo a tus datos\n"
                            "3. Verás el valor de k en los resultados\n"
                            "4. La gráfica mostrará el ajuste teórico vs experimental\n\n"
                            "k representa qué tan rápido se enfría el objeto.",
                    "imagen": "🔬"
                },
                {
                    "titulo": "Paso 4: Consultas y Predicciones 🔮",
                    "texto": "Ahora puedes hacer predicciones:\n\n"
                            "• ¿Cuándo llegará a X temperatura?\n"
                            "  → Ingresa temperatura deseada\n\n"
                            "• ¿Qué temperatura tendrá en X tiempo?\n"
                            "  → Ingresa tiempo futuro\n\n"
                            "Los resultados aparecerán en la sección de consultas.",
                    "imagen": "🎯"
                },
                {
                    "titulo": "Paso 5: Exportar Resultados 💾",
                    "texto": "Para guardar tu trabajo:\n\n"
                            "• Haz clic en '💾 Exportar a CSV'\n"
                            "• Se guardará un archivo con:\n"
                            "  - Parámetros del modelo\n"
                            "  - Datos experimentales\n"
                            "  - Valor de k calculado\n"
                            "  - Predicciones del modelo\n\n"
                            "¡Perfecto para reportes!",
                    "imagen": "📁"
                },
                {
                    "titulo": "¡Tutorial Completado! 🎉",
                    "texto": "Ya estás listo para usar el Modelo de Enfriamiento de Newton.\n\n"
                            "Consejos adicionales:\n"
                            "• Usa el botón ❓ para ayuda específica\n"
                            "• Pasa el mouse sobre campos para ver tooltips\n"
                            "• Puedes limpiar datos con '🗑️ Limpiar'\n"
                            "• Experimenta con diferentes valores\n\n"
                            "¡Buena suerte con tus cálculos!",
                    "imagen": "🚀"
                }
            ]
        else:  # radioactivo
            self.pasos = [
                {
                    "titulo": "¡Bienvenido al Modelo de Desintegración Radioactiva! ☢️",
                    "texto": "Este tutorial te guiará para usar la aplicación de datación.\n\n"
                            "Aprenderás a:\n"
                            "• Seleccionar isótopos radioactivos\n"
                            "• Calcular edad de muestras\n"
                            "• Predecir desintegración\n"
                            "• Analizar resultados\n\n"
                            "¿Deseas continuar con el tutorial?",
                    "imagen": "🎓"
                },
                {
                    "titulo": "Paso 1: Seleccionar Isótopo ☢️",
                    "texto": "Primero elige el isótopo radioactivo:\n\n"
                            "• Selecciona de la lista (Carbono-14, Uranio-238, etc.)\n"
                            "• La vida media se carga automáticamente\n"
                            "• Puedes editar la vida media si necesitas\n\n"
                            "Para datación arqueológica usa: Carbono-14 (5,730 años)\n\n"
                            "Haz clic en '✓ Establecer Isótopo'",
                    "imagen": "⚛️"
                },
                {
                    "titulo": "Paso 2: Calcular Edad 📅",
                    "texto": "Para datar una muestra:\n\n"
                            "1. Ingresa el porcentaje de material restante\n"
                            "   Ejemplo: Si quedó 65% de C-14\n\n"
                            "2. Haz clic en 'Calcular'\n\n"
                            "3. Verás:\n"
                            "   • Edad en años\n"
                            "   • Número de vidas medias transcurridas\n"
                            "   • Punto marcado en la gráfica",
                    "imagen": "🔍"
                },
                {
                    "titulo": "Paso 3: Predicciones Futuras ⏰",
                    "texto": "Para predecir desintegración futura:\n\n"
                            "• Ingresa tiempo en años\n"
                            "• Calcula porcentaje restante\n\n"
                            "O al revés:\n"
                            "• Ingresa cantidad inicial\n"
                            "• Ingresa tiempo\n"
                            "• Calcula cantidad restante\n\n"
                            "Útil para estudios de seguridad nuclear.",
                    "imagen": "⏳"
                },
                {
                    "titulo": "Paso 4: Interpretar Resultados 📊",
                    "texto": "Los resultados muestran:\n\n"
                            "• Valores numéricos precisos\n"
                            "• Ecuaciones aplicadas\n"
                            "• Gráfica de desintegración\n"
                            "• Líneas de referencia (50%)\n\n"
                            "La curva exponencial muestra cómo disminuye\n"
                            "el material radioactivo con el tiempo.",
                    "imagen": "📈"
                },
                {
                    "titulo": "¡Tutorial Completado! 🎉",
                    "texto": "Ya estás listo para usar el Modelo Radioactivo.\n\n"
                            "Consejos:\n"
                            "• Usa el botón ❓ para ayuda\n"
                            "• Experimenta con diferentes isótopos\n"
                            "• Compara resultados en la gráfica\n"
                            "• Limpia resultados para nuevos cálculos\n\n"
                            "¡Excelente para datación científica!",
                    "imagen": "🚀"
                }
            ]
    
    def verificar_primera_vez(self):
        """Verifica si es la primera vez que se ejecuta"""
        config_file = os.path.join(os.path.dirname(__file__), "config_tutorial.json")
        
        if not os.path.exists(config_file):
            return True
        
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
                return not config.get(f"tutorial_{self.modelo_tipo}_completado", False)
        except:
            return True
    
    def marcar_completado(self):
        """Marca el tutorial como completado"""
        config_file = os.path.join(os.path.dirname(__file__), "config_tutorial.json")
        
        try:
            if os.path.exists(config_file):
                with open(config_file, 'r') as f:
                    config = json.load(f)
            else:
                config = {}
            
            config[f"tutorial_{self.modelo_tipo}_completado"] = True
            
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=4)
        except Exception as e:
            print(f"Error al guardar configuración: {e}")
    
    def mostrar(self):
        """Mostrar el tutorial"""
        if not self.verificar_primera_vez():
            return
        
        self.paso_actual = 0
        self.mostrar_paso()
    
    def mostrar_paso(self):
        """Mostrar un paso del tutorial"""
        if self.paso_actual >= len(self.pasos):
            self.marcar_completado()
            return
        
        paso = self.pasos[self.paso_actual]
        
        # Crear ventana del tutorial
        self.ventana = tk.Toplevel(self.root)
        self.ventana.title(f"Tutorial - Paso {self.paso_actual + 1}/{len(self.pasos)}")
        self.ventana.geometry("650x550")
        self.ventana.transient(self.root)
        self.ventana.grab_set()
        
        # Centrar ventana
        self.ventana.update_idletasks()
        x = (self.ventana.winfo_screenwidth() // 2) - (self.ventana.winfo_width() // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (self.ventana.winfo_height() // 2)
        self.ventana.geometry(f"+{x}+{y}")
        
        # Fondo
        self.ventana.configure(bg='#f5f7fa')
        
        # Frame principal con padding
        container = tk.Frame(self.ventana, bg='#f5f7fa')
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=(20, 0))
        
        # Canvas con scrollbar para contenido
        canvas = tk.Canvas(container, bg='#f5f7fa', highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        
        # Frame scrollable
        scrollable_frame = tk.Frame(canvas, bg='#f5f7fa')
        
        # Configurar el canvas para que se ajuste al contenido
        def _configure_scroll(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind("<Configure>", _configure_scroll)
        
        # Crear ventana en el canvas con ancho específico
        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=590)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Habilitar scroll con rueda del mouse
        def _on_mousewheel(event):
            try:
                canvas.yview_scroll(int(-1*(event.delta/120)), "units")
            except:
                pass
        canvas.bind("<MouseWheel>", _on_mousewheel)
        scrollable_frame.bind("<MouseWheel>", _on_mousewheel)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Icono grande
        icono_label = tk.Label(
            scrollable_frame,
            text=paso["imagen"],
            font=("Segoe UI", 60),
            bg='#f5f7fa'
        )
        icono_label.pack(pady=(10, 20))
        
        # Título
        titulo_label = tk.Label(
            scrollable_frame,
            text=paso["titulo"],
            font=("Segoe UI", 16, "bold"),
            bg='#f5f7fa',
            fg='#2c3e50'
        )
        titulo_label.pack(pady=(0, 15))
        
        # Texto
        texto_frame = tk.Frame(scrollable_frame, bg='white', relief=tk.FLAT, borderwidth=1)
        texto_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20), padx=10)
        
        texto_label = tk.Label(
            texto_frame,
            text=paso["texto"],
            font=("Segoe UI", 10),
            bg='white',
            fg='#2c3e50',
            justify=tk.LEFT,
            wraplength=540,
            padx=20,
            pady=20
        )
        texto_label.pack()
        
        # Frame inferior fijo (barra de progreso + botones)
        bottom_frame = tk.Frame(self.ventana, bg='#f5f7fa')
        bottom_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=(0, 20))
        
        # Barra de progreso
        progress_frame = tk.Frame(bottom_frame, bg='#f5f7fa')
        progress_frame.pack(fill=tk.X, pady=(0, 15))
        
        for i in range(len(self.pasos)):
            color = '#3282b8' if i <= self.paso_actual else '#dde2e8'
            tk.Frame(
                progress_frame,
                bg=color,
                height=4,
                width=520 // len(self.pasos) - 5
            ).pack(side=tk.LEFT, padx=2)
        
        # Botones
        btn_frame = tk.Frame(bottom_frame, bg='#f5f7fa')
        btn_frame.pack(fill=tk.X)
        
        if self.paso_actual > 0:
            btn_anterior = tk.Button(
                btn_frame,
                text="← Anterior",
                command=self.paso_anterior,
                bg='#95a5a6',
                fg='white',
                font=("Segoe UI", 10, "bold"),
                relief=tk.FLAT,
                padx=20,
                pady=10,
                cursor="hand2"
            )
            btn_anterior.pack(side=tk.LEFT, padx=(0, 10))
        
        btn_saltar = tk.Button(
            btn_frame,
            text="Saltar Tutorial",
            command=self.cerrar_tutorial,
            bg='#e74c3c',
            fg='white',
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2"
        )
        btn_saltar.pack(side=tk.LEFT)
        
        if self.paso_actual < len(self.pasos) - 1:
            texto_btn = "Siguiente →"
        else:
            texto_btn = "¡Finalizar! 🎉"
        
        btn_siguiente = tk.Button(
            btn_frame,
            text=texto_btn,
            command=self.paso_siguiente,
            bg='#27ae60',
            fg='white',
            font=("Segoe UI", 10, "bold"),
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2"
        )
        btn_siguiente.pack(side=tk.RIGHT)
    
    def paso_siguiente(self):
        """Ir al siguiente paso"""
        if self.ventana:
            self.ventana.destroy()
        self.paso_actual += 1
        if self.paso_actual < len(self.pasos):
            self.mostrar_paso()
        else:
            self.marcar_completado()
    
    def paso_anterior(self):
        """Volver al paso anterior"""
        if self.ventana:
            self.ventana.destroy()
        self.paso_actual -= 1
        if self.paso_actual >= 0:
            self.mostrar_paso()
    
    def cerrar_tutorial(self):
        """Cerrar el tutorial"""
        if self.ventana:
            self.ventana.destroy()
        self.marcar_completado()


class VentanaAyuda:
    """
    Ventana de ayuda completa con pestañas
    """
    def __init__(self, root, modelo_tipo="newton"):
        self.root = root
        self.modelo_tipo = modelo_tipo
        self.ventana = None
    
    def mostrar(self):
        """Mostrar ventana de ayuda"""
        self.ventana = tk.Toplevel(self.root)
        self.ventana.title("Centro de Ayuda")
        self.ventana.geometry("800x600")
        self.ventana.transient(self.root)
        
        # Centrar ventana
        self.ventana.update_idletasks()
        x = (self.ventana.winfo_screenwidth() // 2) - (self.ventana.winfo_width() // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (self.ventana.winfo_height() // 2)
        self.ventana.geometry(f"+{x}+{y}")
        
        # Crear notebook con pestañas
        notebook = ttk.Notebook(self.ventana)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Pestaña 1: Guía Rápida
        self.crear_pestaña_guia(notebook)
        
        # Pestaña 2: Ejemplos
        self.crear_pestaña_ejemplos(notebook)
        
        # Pestaña 3: Preguntas Frecuentes
        self.crear_pestaña_faq(notebook)
        
        # Pestaña 4: Teoría
        self.crear_pestaña_teoria(notebook)
    
    def crear_pestaña_guia(self, notebook):
        """Crear pestaña de guía rápida"""
        frame = tk.Frame(notebook, bg='white')
        notebook.add(frame, text="📖 Guía Rápida")
        
        # Scrollbar
        canvas = tk.Canvas(frame, bg='white')
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Contenido según el modelo
        if self.modelo_tipo == "newton":
            contenido = [
                ("🌡️ Parámetros Iniciales", 
                 "1. Ingresa la temperatura inicial del objeto\n"
                 "2. Ingresa la temperatura del ambiente\n"
                 "3. Haz clic en 'Establecer Parámetros'"),
                
                ("📊 Datos Experimentales",
                 "1. Ingresa tiempo en segundos\n"
                 "2. Ingresa temperatura medida en °C\n"
                 "3. Haz clic en 'Agregar Dato'\n"
                 "4. Repite para todas tus mediciones"),
                
                ("⚡ Calcular k",
                 "1. Necesitas al menos 2 datos experimentales\n"
                 "2. Haz clic en 'Calcular k'\n"
                 "3. El sistema ajustará el modelo automáticamente\n"
                 "4. Verás el resultado en la sección de Resultados"),
                
                ("🔮 Consultas",
                 "Después de calcular k, puedes:\n"
                 "• Predecir cuándo llegará a una temperatura\n"
                 "• Calcular qué temperatura tendrá en un tiempo\n"
                 "Los resultados aparecen en la caja de consultas"),
                
                ("💾 Exportar",
                 "Haz clic en 'Exportar a CSV' para guardar:\n"
                 "• Todos tus datos\n"
                 "• Parámetros del modelo\n"
                 "• Valor de k\n"
                 "• Predicciones")
            ]
        else:  # radioactivo
            contenido = [
                ("☢️ Seleccionar Isótopo",
                 "1. Elige un isótopo de la lista desplegable\n"
                 "2. La vida media se carga automáticamente\n"
                 "3. Puedes editar la vida media si es necesario\n"
                 "4. Haz clic en 'Establecer Isótopo'"),
                
                ("📅 Calcular Edad",
                 "1. Ingresa el porcentaje de material restante\n"
                 "2. Haz clic en 'Calcular'\n"
                 "3. Verás la edad en años\n"
                 "4. El punto se marca en la gráfica"),
                
                ("⏰ Predicciones",
                 "Puedes calcular:\n"
                 "• Porcentaje restante después de X años\n"
                 "• Cantidad restante dado tiempo y cantidad inicial\n"
                 "Ingresa los datos y haz clic en 'Calcular'"),
                
                ("📊 Interpretar Resultados",
                 "• Los resultados aparecen en texto\n"
                 "• La gráfica muestra la curva de desintegración\n"
                 "• Líneas punteadas marcan referencias importantes\n"
                 "• Usa 'Limpiar Resultados' para nuevos cálculos")
            ]
        
        for i, (titulo, texto) in enumerate(contenido):
            # Frame para cada sección
            seccion_frame = tk.Frame(scrollable_frame, bg='#f5f7fa', relief=tk.FLAT, borderwidth=1)
            seccion_frame.pack(fill=tk.X, padx=20, pady=10)
            
            # Título
            tk.Label(
                seccion_frame,
                text=titulo,
                font=("Segoe UI", 12, "bold"),
                bg='#f5f7fa',
                fg='#2c3e50',
                anchor='w'
            ).pack(fill=tk.X, padx=15, pady=(15, 5))
            
            # Texto
            tk.Label(
                seccion_frame,
                text=texto,
                font=("Segoe UI", 10),
                bg='#f5f7fa',
                fg='#2c3e50',
                justify=tk.LEFT,
                anchor='w'
            ).pack(fill=tk.X, padx=15, pady=(5, 15))
    
    def crear_pestaña_ejemplos(self, notebook):
        """Crear pestaña de ejemplos"""
        frame = tk.Frame(notebook, bg='white')
        notebook.add(frame, text="💡 Ejemplos")
        
        # Scrollbar
        canvas = tk.Canvas(frame, bg='white')
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        if self.modelo_tipo == "newton":
            ejemplos = [
                {
                    "titulo": "☕ Ejemplo 1: Café Enfriándose",
                    "problema": "Un café a 90°C se coloca en una habitación a 25°C. "
                               "Después de 10 minutos (600s) está a 60°C.",
                    "solucion": "Pasos:\n"
                               "1. T_inicial = 90°C\n"
                               "2. T_ambiente = 25°C\n"
                               "3. Datos: (0s, 90°C), (600s, 60°C)\n"
                               "4. Calcular k → k ≈ 0.001032 s⁻¹\n"
                               "5. Pregunta: ¿Cuándo estará a 50°C?\n"
                               "   Respuesta: ≈ 926 segundos (15.4 min)"
                },
                {
                    "titulo": "🧊 Ejemplo 2: Refresco Calentándose",
                    "problema": "Un refresco a 5°C se deja en una habitación a 22°C. "
                               "Después de 30 minutos está a 15°C.",
                    "solucion": "Pasos:\n"
                               "1. T_inicial = 5°C\n"
                               "2. T_ambiente = 22°C\n"
                               "3. Datos: (0s, 5°C), (1800s, 15°C)\n"
                               "4. Calcular k\n"
                               "5. Predecir temperatura en 1 hora"
                },
                {
                    "titulo": "🍲 Ejemplo 3: Sopa Enfriándose",
                    "problema": "Una sopa a 95°C se sirve en un plato a 20°C de ambiente.",
                    "solucion": "Toma mediciones cada 5 minutos y calcula:\n"
                               "• ¿Cuándo estará a temperatura ideal (65°C)?\n"
                               "• ¿Qué temperatura tendrá en 20 minutos?"
                }
            ]
        else:  # radioactivo
            ejemplos = [
                {
                    "titulo": "🌳 Ejemplo 1: Madera Antigua",
                    "problema": "Se encuentra madera en la Amazonía con 65% de C-14 restante.",
                    "solucion": "Pasos:\n"
                               "1. Isótopo: Carbono-14 (T₁/₂ = 5730 años)\n"
                               "2. Porcentaje: 65%\n"
                               "3. Calcular edad\n"
                               "4. Resultado: ≈ 3,561 años\n"
                               "5. Equivalente a 0.62 vidas medias"
                },
                {
                    "titulo": "🦴 Ejemplo 2: Fósil Prehistórico",
                    "problema": "Un fósil tiene solo 12.5% de C-14.",
                    "solucion": "Pasos:\n"
                               "1. 12.5% = 1/8 del original\n"
                               "2. Han pasado 3 vidas medias\n"
                               "3. Edad = 3 × 5730 = 17,190 años\n"
                               "4. Era del Paleolítico Superior"
                },
                {
                    "titulo": "🏛️ Ejemplo 3: Artefacto Egipcio",
                    "problema": "Un papiro tiene 88% de C-14. ¿De qué época es?",
                    "solucion": "Calcula:\n"
                               "• Edad aproximada\n"
                               "• Compara con historia egipcia\n"
                               "• Verifica si coincide con dinastías conocidas"
                }
            ]
        
        for ejemplo in ejemplos:
            # Frame del ejemplo
            ej_frame = tk.Frame(scrollable_frame, bg='#e8f4f8', relief=tk.SOLID, borderwidth=1)
            ej_frame.pack(fill=tk.X, padx=20, pady=10)
            
            # Título
            tk.Label(
                ej_frame,
                text=ejemplo["titulo"],
                font=("Segoe UI", 12, "bold"),
                bg='#e8f4f8',
                fg='#2c3e50',
                anchor='w'
            ).pack(fill=tk.X, padx=15, pady=(15, 5))
            
            # Problema
            tk.Label(
                ej_frame,
                text=f"Problema: {ejemplo['problema']}",
                font=("Segoe UI", 10),
                bg='#e8f4f8',
                fg='#34495e',
                justify=tk.LEFT,
                anchor='w',
                wraplength=700
            ).pack(fill=tk.X, padx=15, pady=5)
            
            # Solución
            tk.Label(
                ej_frame,
                text=f"Solución:\n{ejemplo['solucion']}",
                font=("Segoe UI", 9),
                bg='#e8f4f8',
                fg='#2c3e50',
                justify=tk.LEFT,
                anchor='w',
                wraplength=700
            ).pack(fill=tk.X, padx=15, pady=(5, 15))
    
    def crear_pestaña_faq(self, notebook):
        """Crear pestaña de preguntas frecuentes"""
        frame = tk.Frame(notebook, bg='white')
        notebook.add(frame, text="❓ FAQ")
        
        # Scrollbar
        canvas = tk.Canvas(frame, bg='white')
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        if self.modelo_tipo == "newton":
            faqs = [
                ("¿Qué es k?", 
                 "k es la constante de enfriamiento. Indica qué tan rápido el objeto\n"
                 "intercambia calor con el ambiente. Un k más grande significa enfriamiento\n"
                 "más rápido. Se mide en s⁻¹ (por segundo)."),
                
                ("¿Cuántos datos necesito?",
                 "Mínimo 2 puntos experimentales, pero se recomienda tener al menos 4-5\n"
                 "para un ajuste más preciso. Más datos = mejor modelo."),
                
                ("¿Por qué mi k es negativo?",
                 "Si k sale negativo, revisa que:\n"
                 "• T_inicial sea diferente de T_ambiente\n"
                 "• Los datos experimentales sean consistentes\n"
                 "• El objeto se esté enfriando (o calentando) correctamente"),
                
                ("¿Qué unidades usar?",
                 "• Temperatura: °Celsius\n"
                 "• Tiempo: segundos (puedes convertir minutos×60)\n"
                 "• k resultará en s⁻¹"),
                
                ("¿El modelo siempre funciona?",
                 "El modelo de Newton es una aproximación válida cuando:\n"
                 "• La diferencia de temperatura no es muy grande\n"
                 "• El ambiente es uniforme\n"
                 "• No hay fuentes de calor adicionales")
            ]
        else:  # radioactivo
            faqs = [
                ("¿Qué es la vida media?",
                 "Es el tiempo que tarda la mitad del material radioactivo en desintegrarse.\n"
                 "Por ejemplo, si empiezas con 100g y la vida media es 5730 años (C-14),\n"
                 "en 5730 años te quedarán 50g, en 11460 años 25g, etc."),
                
                ("¿Por qué usar C-14?",
                 "El Carbono-14 es ideal para datación arqueológica porque:\n"
                 "• Está presente en todos los seres vivos\n"
                 "• Su vida media (5730 años) es perfecta para historia humana\n"
                 "• Permite datar hasta ~50,000 años"),
                
                ("¿Qué es lambda (λ)?",
                 "λ es la constante de desintegración. Se relaciona con la vida media:\n"
                 "λ = ln(2) / T₁/₂\n"
                 "Indica la probabilidad de desintegración por unidad de tiempo."),
                
                ("¿Cuándo usar otros isótopos?",
                 "• Uranio-238: rocas muy antiguas (millones de años)\n"
                 "• Radio-226: estudios geológicos\n"
                 "• Cobalto-60: aplicaciones médicas\n"
                 "Depende de la escala de tiempo que necesites"),
                
                ("¿Qué tan preciso es?",
                 "La precisión depende de:\n"
                 "• Calidad de la medición del porcentaje restante\n"
                 "• Contaminación de la muestra\n"
                 "• Calibración correcta\n"
                 "Típicamente ±50-100 años para C-14")
            ]
        
        for i, (pregunta, respuesta) in enumerate(faqs):
            # Frame de la FAQ
            faq_frame = tk.Frame(scrollable_frame, bg='#fff9e6', relief=tk.FLAT, borderwidth=1)
            faq_frame.pack(fill=tk.X, padx=20, pady=8)
            
            # Pregunta
            tk.Label(
                faq_frame,
                text=f"❓ {pregunta}",
                font=("Segoe UI", 11, "bold"),
                bg='#fff9e6',
                fg='#2c3e50',
                anchor='w'
            ).pack(fill=tk.X, padx=15, pady=(10, 5))
            
            # Respuesta
            tk.Label(
                faq_frame,
                text=respuesta,
                font=("Segoe UI", 9),
                bg='#fff9e6',
                fg='#34495e',
                justify=tk.LEFT,
                anchor='w',
                wraplength=700
            ).pack(fill=tk.X, padx=15, pady=(5, 10))
    
    def crear_pestaña_teoria(self, notebook):
        """Crear pestaña de teoría"""
        frame = tk.Frame(notebook, bg='white')
        notebook.add(frame, text="🎓 Teoría")
        
        # Scrollbar
        canvas = tk.Canvas(frame, bg='white')
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        if self.modelo_tipo == "newton":
            teoria = """
🌡️ LEY DE ENFRIAMIENTO DE NEWTON

Ecuación Diferencial:
    dT/dt = -k(T - T_amb)

Donde:
    • T = temperatura del objeto
    • t = tiempo
    • k = constante de enfriamiento
    • T_amb = temperatura del ambiente

Solución Analítica:
    T(t) = T_amb + (T₀ - T_amb) × e^(-kt)

Donde:
    • T₀ = temperatura inicial

Interpretación:
    • La temperatura del objeto tiende exponencialmente hacia T_amb
    • k determina qué tan rápido ocurre el proceso
    • k depende del material, superficie y medio

Aplicaciones:
    • Medicina forense (hora de muerte)
    • Industria alimentaria (enfriamiento de productos)
    • Ingeniería (sistemas de enfriamiento)
    • Ciencia de materiales

Limitaciones:
    • Válido solo para diferencias pequeñas de temperatura
    • Asume ambiente uniforme
    • No considera radiación (Ley de Stefan-Boltzmann)
"""
        else:  # radioactivo
            teoria = """
☢️ DESINTEGRACIÓN RADIOACTIVA

Ecuación Diferencial:
    dN/dt = -λN

Donde:
    • N = cantidad de material radioactivo
    • t = tiempo
    • λ = constante de desintegración

Solución Analítica:
    N(t) = N₀ × e^(-λt)

Vida Media:
    T₁/₂ = ln(2) / λ ≈ 0.693 / λ

Después de n vidas medias:
    N(t) = N₀ × (1/2)^n

Datación por C-14:
    • Los seres vivos absorben C-14 del ambiente
    • Al morir, el C-14 comienza a decaer
    • Midiendo el % restante, calculamos la edad
    • Fórmula: t = -ln(N/N₀) / λ

Aplicaciones:
    • Arqueología (datación de artefactos)
    • Geología (edad de rocas)
    • Medicina (tratamientos con radiación)
    • Energía nuclear (seguridad)

Precisión:
    • C-14: hasta ~50,000 años
    • U-238: hasta 4,500 millones de años
    • Limitada por contaminación y medición
"""
        
        # Título
        tk.Label(
            scrollable_frame,
            text="📚 Fundamentos Teóricos",
            font=("Segoe UI", 14, "bold"),
            bg='white',
            fg='#2c3e50'
        ).pack(pady=20)
        
        # Frame con teoría
        teoria_frame = tk.Frame(scrollable_frame, bg='#f0f8ff', relief=tk.SOLID, borderwidth=1)
        teoria_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Texto de teoría
        tk.Label(
            teoria_frame,
            text=teoria,
            font=("Consolas", 9),
            bg='#f0f8ff',
            fg='#2c3e50',
            justify=tk.LEFT,
            anchor='nw'
        ).pack(fill=tk.BOTH, padx=20, pady=20)
