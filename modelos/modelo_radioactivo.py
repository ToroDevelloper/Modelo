"""
Módulo de Lógica para el Modelo de Desintegración Radioactiva
===============================================================

Ecuación diferencial: dN/dt = -λN
Solución: N(t) = N₀ * e^(-λt)

Donde:
- N(t) = cantidad de material radioactivo en el tiempo t
- N₀ = cantidad inicial
- λ = constante de desintegración
- t = tiempo

Relación con vida media (半衰期):
λ = ln(2) / T₁/₂

Para porcentajes:
P(t) = 100 * e^(-λt)  donde P es el porcentaje restante
"""
import numpy as np

# Constantes conocidas (vida media en años)
VIDAS_MEDIAS = {
    'Carbono-14': 5730,
    'Uranio-238': 4.468e9,
    'Radio-226': 1600,
    'Cobalto-60': 5.27,
    'Yodo-131': 8.02 / 365.25,  # 8.02 días en años
    'Plutonio-239': 24100,
    'Cesio-137': 30.17,
    'Tritio': 12.32,
}

def calcular_lambda(vida_media):
    """
    Calcula la constante de desintegración λ a partir de la vida media.
    
    λ = ln(2) / T₁/₂
    
    Parámetros:
    - vida_media: Vida media del isótopo (en la unidad de tiempo deseada)
    
    Retorna:
    - λ (constante de desintegración)
    """
    return np.log(2) / vida_media

def calcular_vida_media(lambd):
    """
    Calcula la vida media a partir de λ.
    
    T₁/₂ = ln(2) / λ
    """
    return np.log(2) / lambd

def calcular_cantidad_restante(N0, lambd, tiempo):
    """
    Calcula la cantidad de material radioactivo restante.
    
    N(t) = N₀ * e^(-λt)
    
    Parámetros:
    - N0: Cantidad inicial
    - lambd: Constante de desintegración
    - tiempo: Tiempo transcurrido
    
    Retorna:
    - Cantidad restante
    """
    return N0 * np.exp(-lambd * tiempo)

def calcular_porcentaje_restante(lambd, tiempo):
    """
    Calcula el porcentaje de material restante.
    
    P(t) = 100 * e^(-λt)
    
    Parámetros:
    - lambd: Constante de desintegración
    - tiempo: Tiempo transcurrido
    
    Retorna:
    - Porcentaje restante (0-100)
    """
    return 100 * np.exp(-lambd * tiempo)

def calcular_tiempo_desde_porcentaje(porcentaje_restante, lambd):
    """
    Calcula cuánto tiempo ha pasado dado el porcentaje restante.
    
    De N(t) = N₀ * e^(-λt)
    Dividiendo: N(t)/N₀ = e^(-λt)
    Aplicando ln: ln(N(t)/N₀) = -λt
    Despejando: t = -ln(N(t)/N₀) / λ
    
    Para porcentaje: t = -ln(P/100) / λ
    
    Parámetros:
    - porcentaje_restante: Porcentaje actual (0-100)
    - lambd: Constante de desintegración
    
    Retorna:
    - Tiempo transcurrido
    """
    if porcentaje_restante <= 0 or porcentaje_restante > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")
    
    tiempo = -np.log(porcentaje_restante / 100) / lambd
    return tiempo

def calcular_tiempo_desde_cantidad(N_actual, N_inicial, lambd):
    """
    Calcula cuánto tiempo ha pasado dadas las cantidades inicial y actual.
    
    t = -ln(N/N₀) / λ
    
    Parámetros:
    - N_actual: Cantidad actual
    - N_inicial: Cantidad inicial
    - lambd: Constante de desintegración
    
    Retorna:
    - Tiempo transcurrido
    """
    if N_actual <= 0 or N_actual > N_inicial:
        raise ValueError("La cantidad actual debe ser positiva y menor o igual a la inicial")
    
    tiempo = -np.log(N_actual / N_inicial) / lambd
    return tiempo

def calcular_cantidad_inicial(N_actual, lambd, tiempo):
    """
    Calcula la cantidad inicial dado el tiempo transcurrido.
    
    De N(t) = N₀ * e^(-λt)
    Despejando: N₀ = N(t) / e^(-λt) = N(t) * e^(λt)
    
    Parámetros:
    - N_actual: Cantidad actual
    - lambd: Constante de desintegración
    - tiempo: Tiempo transcurrido
    
    Retorna:
    - Cantidad inicial
    """
    return N_actual * np.exp(lambd * tiempo)

def calcular_vidas_medias_transcurridas(tiempo, vida_media):
    """
    Calcula cuántas vidas medias han transcurrido.
    
    n = t / T₁/₂
    
    Parámetros:
    - tiempo: Tiempo transcurrido
    - vida_media: Vida media del isótopo
    
    Retorna:
    - Número de vidas medias
    """
    return tiempo / vida_media

def obtener_vida_media_isotopo(nombre_isotopo):
    """
    Obtiene la vida media de un isótopo conocido.
    
    Parámetros:
    - nombre_isotopo: Nombre del isótopo
    
    Retorna:
    - Vida media en años (o None si no se encuentra)
    """
    return VIDAS_MEDIAS.get(nombre_isotopo, None)
