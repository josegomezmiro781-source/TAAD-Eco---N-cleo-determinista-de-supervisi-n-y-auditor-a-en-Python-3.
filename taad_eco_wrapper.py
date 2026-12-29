"""TAAD Eco Wrapper: pre-acondicionamiento determinista sobre el lazo PD.

Arquitectura: Planner -> PD -> TAAD Eco Wrapper -> Actuator Limits.
No modifica seguridad funcional certificada ni electronica critica.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class EstadoWrapper:
    """Estado interno acotado entre ciclos de control."""

    salida_previa: float = 0.0
    modo_seguro: bool = False


@dataclass
class ResultadoWrapper:
    """Salida acondicionada y telemetria minima del ciclo."""

    comando: float
    saturado: bool
    modo_seguro: bool


def aplicar_taad_eco(
    cmd_pd: float,
    lectura_sensor: float,
    limite_actuador: float,
    estado: EstadoWrapper,
    *,
    forzar_contencion: bool = False,
    umbral_desvio: float = 10.0,
    ganancia_nominal: float = 0.85,
    ganancia_contencion: float = 0.50,
    factor_retencion: float = 0.50,
) -> ResultadoWrapper:
    """Acondiciona la consigna del lazo PD antes de los limites de actuador."""
    limite = abs(float(limite_actuador))

    if forzar_contencion:
        comando = max(-limite, min(limite, estado.salida_previa * factor_retencion))
        estado.salida_previa = comando
        estado.modo_seguro = True
        return ResultadoWrapper(comando=comando, saturado=False, modo_seguro=True)

    desvio = abs(float(cmd_pd) - float(lectura_sensor))
    ganancia = ganancia_nominal if desvio < umbral_desvio else ganancia_contencion
    mezcla = (float(cmd_pd) * ganancia) + (estado.salida_previa * (1.0 - ganancia))

    saturado = abs(mezcla) > limite
    comando = max(-limite, min(limite, mezcla))

    estado.salida_previa = comando
    estado.modo_seguro = False
    return ResultadoWrapper(comando=comando, saturado=saturado, modo_seguro=False)
