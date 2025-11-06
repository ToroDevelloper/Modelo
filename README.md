# ⚗️ MODELOS DE ECUACIONES DIFERENCIALES

Sistema integrado con dos modelos matemáticos para resolver problemas de ecuaciones diferenciales.

---

## 📋 CONTENIDO

1. [Modelo de Enfriamiento de Newton](#-modelo-de-enfriamiento-de-newton)
2. [Modelo de Desintegración Radioactiva](#-modelo-de-desintegración-radioactiva)
3. [Cómo Usar](#-cómo-usar)
4. [Archivos del Proyecto](#-archivos-del-proyecto)

---

## 🌡️ MODELO DE ENFRIAMIENTO DE NEWTON

### Descripción
Analiza cómo los objetos se enfrían o calientan en diferentes ambientes.

### Ecuación
```
dT/dt = -k(T - T_ambiente)
```

### Características
- ✅ Calcular constante k automáticamente
- ✅ Predecir temperatura en cualquier tiempo
- ✅ Calcular tiempo para alcanzar temperatura deseada
- ✅ Visualización gráfica de la curva de enfriamiento
- ✅ Comparación con datos experimentales
- ✅ Exportación de resultados a CSV

### Ejemplo de Uso
**Problema:** Un café a 90°C se enfría en una habitación a 25°C. Después de 10 minutos está a 60°C.
- **Entrada:** Datos experimentales (tiempo, temperatura)
- **Salida:** k = 0.001032 s⁻¹
- **Consultas:** 
  - ¿Cuándo estará a 50°C? → 926 segundos
  - ¿Qué temperatura en 15 min? → 50.68°C

---

## ☢️ MODELO DE DESINTEGRACIÓN RADIOACTIVA

### Descripción
Datación con Carbono-14 y otros isótopos radiactivos.

### Ecuación
```
dN/dt = -λN
N(t) = N₀ × e^(-λt)
```

### Características
- ✅ Múltiples isótopos disponibles (C-14, U-238, etc.)
- ✅ Calcular edad de muestras arqueológicas
- ✅ Predecir desintegración futura
- ✅ Calcular cantidad restante
- ✅ Visualización de la curva de desintegración
- ✅ Vida media configurable

### Isótopos Disponibles
- **Carbono-14** (5,730 años) - Datación arqueológica
- **Uranio-238** (4.468 mil millones años) - Datación geológica
- **Radio-226** (1,600 años)
- **Plutonio-239** (24,100 años)
- **Cesio-137** (30.17 años)
- **Tritio** (12.32 años)
- Y más...

### Ejemplo de Uso
**Problema:** Una madera antigua tiene 65% de C-14. ¿Cuántos años tiene?
- **Entrada:** 65% de C-14 restante
- **Salida:** 3,561.13 años
- **Equivalente:** 0.6215 vidas medias del C-14

---

## 🚀 CÓMO USAR

### Opción 1: Menú Principal (RECOMENDADO)
```bash
python main.py
```
Se abrirá un menú donde puedes elegir entre ambos modelos y navegar entre ellos.

### Opción 2: Modelos Individuales
```bash
# Solo Enfriamiento de Newton
python main_enfriamiento.py

# Solo Desintegración Radioactiva
python main_radioactivo.py
```

### Opción 3: Ejemplos y Problemas Resueltos
```bash
# Problema del café enfriándose
python problema_cafe.py

# Problema de la madera en la Amazonía
python problema_amazonia.py

# Generar datos de ejemplo
python ejemplo_datos.py
```

---

## 📁 ESTRUCTURA DEL PROYECTO

```
Modelo/
├── 📄 main.py                    # Punto de entrada principal
├── 📄 README.md                  # Este archivo
│
├── 📁 modelos/                   # 📐 MODELOS MATEMÁTICOS (Lógica)
│   ├── modelo.py                 # Enfriamiento de Newton
│   ├── modelo_radioactivo.py     # Decaimiento Radiactivo
│   └── README.md
│
├── 📁 interfaces/                # 🖥️ INTERFACES GRÁFICAS (Presentación)
│   ├── menu_principal.py         # Menú de navegación
│   ├── gui.py                    # GUI de Newton
│   ├── gui_radioactivo.py        # GUI Radiactiva
│   └── README.md
│
├── 📁 ayuda/                     # 📚 SISTEMA DE AYUDA (Servicios)
│   ├── sistema_ayuda.py          # Tooltips, tutorial, centro de ayuda
│   ├── config_tutorial.json      # Estado del tutorial (auto-generado)
│   └── README.md
│
├── 📁 docs/                      # 📄 DOCUMENTACIÓN
│   ├── DOCUMENTACION_TECNICA.md  # Documentación completa
│   └── README.md
│
└── 📁 __pycache__/               # Cache de Python (ignorar)
```

### Arquitectura por Capas

**Capa de Presentación** (interfaces/):
- Maneja la interfaz gráfica con tkinter
- Captura eventos del usuario
- Visualiza resultados con matplotlib

**Capa de Lógica** (modelos/):
- Implementa ecuaciones diferenciales
- Cálculos matemáticos puros
- Independiente de la GUI

**Capa de Servicios** (ayuda/):
- Provee asistencia al usuario
- Tutoriales interactivos
- Centro de ayuda
- Persistencia de configuración

### Archivos Adicionales (Legacy)
- **`resultados_newton_k_*.csv`** - Resultados exportados del enfriamiento
- **`datos_cafe_enfriamiento.csv`** - Datos del problema del café
- **`datos_experimentales_ejemplo.csv`** - Datos de ejemplo

---

## 🎯 FUNCIONALIDADES DEL MENÚ PRINCIPAL

### Navegación
- **🌡️ Modelo de Enfriamiento** → Abre la interfaz de enfriamiento de Newton
- **☢️ Modelo Radioactivo** → Abre la interfaz de desintegración radioactiva
- **🏠 Volver al Menú** → Botón en cada modelo para regresar al menú
- **❌ Salir** → Cierra la aplicación

### Ventajas del Menú Integrado
✅ No necesitas cerrar un programa para abrir el otro
✅ Navegación intuitiva entre modelos
✅ Interfaz profesional y moderna
✅ Fácil acceso a todos los modelos

---

## 📊 EJEMPLOS DE PROBLEMAS QUE PUEDES RESOLVER

### Enfriamiento de Newton
1. ¿Cuánto tiempo tarda un objeto en enfriarse?
2. ¿Qué temperatura tendrá en el futuro?
3. ¿Cuál es la constante de enfriamiento k?
4. Comparar modelo teórico con datos experimentales

### Desintegración Radioactiva
1. ¿Cuántos años tiene un fósil?
2. ¿Cuánto material radioactivo quedará?
3. ¿Cuándo se habrá desintegrado cierta cantidad?
4. Datación con diferentes isótopos

---

## 💻 REQUISITOS

- Python 3.7+
- tkinter (incluido con Python)
- numpy
- matplotlib
- scipy
- pandas

### Instalación de dependencias
```bash
pip install numpy matplotlib scipy pandas
```

---

## 👨‍💻 AUTOR

Desarrollado como proyecto educativo para el curso de Ecuaciones Diferenciales.

---

## 📝 NOTAS

- Todos los modelos incluyen visualización gráfica
- Los resultados se muestran en texto claro
- Los datos pueden exportarse para análisis posterior
- Cada modelo tiene ejemplos pre-configurados

---

## 🎓 REFERENCIAS

### Enfriamiento de Newton
- Ecuación: dT/dt = -k(T - T_amb)
- Solución: T(t) = T_amb + (T_0 - T_amb)e^(-kt)

### Desintegración Radioactiva
- Ecuación: dN/dt = -λN
- Solución: N(t) = N₀ × e^(-λt)
- Vida media: T₁/₂ = ln(2) / λ

---

¡Disfruta usando los modelos! 🚀
