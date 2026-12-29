# TAAD Eco — Núcleo determinista de supervisión y auditoría en Python 3

Wrapper no invasivo en Python 3 puro para pre-acondicionamiento determinista sobre el lazo de control:

`Planner -> PD -> TAAD Eco Wrapper -> Actuator Limits`

- No modifica seguridad funcional certificada ni electrónica crítica.
- Sin dependencias externas ni referencias a P vs. NP.

## Archivos

- `taad_eco_wrapper.py` — Estado, resultado y función `aplicar_taad_eco`.
  - SHA-256 de referencia: `34a3bda1c4a762f0bbb6331b3d4f39ed3760e08e29fc346660b7114c8b03fdce`

## Uso rápido

```python
from taad_eco_wrapper import EstadoWrapper, aplicar_taad_eco

estado = EstadoWrapper()
salida = aplicar_taad_eco(
    cmd_pd=25.0,
    lectura_sensor=24.0,
    limite_actuador=100.0,
    estado=estado,
)
```

## Verificación de integridad

```bash
sha256sum taad_eco_wrapper.py
```

## Validación

Las pruebas de estrés y fallos en MuJoCo se mantienen separadas del núcleo y requieren un modelo XML real (sin fallback silencioso).

## Registro y condiciones

- Autor: José Gómez Miró
- Registros: Safe Creative `2612127917406` / `2612125672741`
- Evaluación inicial sin coste. Uso industrial sujeto a acuerdo (5 % de producción) y modificaciones posteriores fuera de alcance bajo presupuesto aparte.
