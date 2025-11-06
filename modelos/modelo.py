"""
Módulo de Lógica para el Modelo de Enfriamiento de Newton
"""
import numpy as np

def predecir_temperatura(tiempo, T_inicial, T_ambiente, k):
    """Predecir temperatura usando el modelo."""
    if k is None:
        return None
    return T_ambiente + (T_inicial - T_ambiente) * np.exp(-k * tiempo)

def calcular_tiempo_para_temperatura(T_target, T_inicial, T_ambiente, k):
    """Calcula el tiempo necesario para alcanzar una temperatura dada."""
    if k is None:
        raise ValueError("La constante 'k' no ha sido calculada.")

    # Validaciones
    if (T_inicial > T_ambiente and (T_target >= T_inicial or T_target <= T_ambiente)) or \
       (T_inicial < T_ambiente and (T_target <= T_inicial or T_target >= T_ambiente)):
        raise ValueError(f"La temperatura debe estar entre {T_inicial}°C y {T_ambiente}°C.")

    if T_target == T_ambiente:
        return float('inf') # Teóricamente, toma tiempo infinito

    numerador = T_target - T_ambiente
    denominador = T_inicial - T_ambiente
    
    if (numerador / denominador) <= 0:
        raise ValueError("Temperatura inalcanzable con los parámetros dados.")

    tiempo = -np.log(numerador / denominador) / k
    return tiempo
