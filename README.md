⁹# TAAD Eco — Núcleo determinista de supervisión y auditoría en Python 3

Wrapper no invasivo en Python 3 puro para pre-acondicionamiento determinista sobre el lazo de control:

`Planner -> PD -> TAAD Eco Wrapper -> Actuator Limits`

- No modifica seguridad funcional certificada ni electrónica crítica.

## Archivos

- `taad_eco_wrapper.py` — Estado, resultado y función `aplicar_taad_eco`.
  - SHA-256 de referencia: `34a3bda1c4a762f0bbb6331b3d4f39ed3760e08e29fc346660b7114c8b03fdce`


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

# TAAD Eco

## Registro y condiciones

* Autor: José Gómez Miró
* Registros: Safe Creative 2612127917406 / 2612125672741
* Sello de referencia: `TAAD_ECO_GUARD_PRO_SAFE_CREATIVE_2612127917406`
* Evaluación inicial sin coste. Uso industrial sujeto a acuerdo (5 % de producción) y modificaciones posteriores fuera de alcance bajo presupuesto aparte.

## Alcance y validación

* Envoltorio no invasivo sobre el lazo PD (`Planner -> PD -> TAAD Eco Wrapper -> Actuator Limits`), sin tocar seguridad funcional certificada ni electrónica crítica.
* Validación en MuJoCo con modelo XML real (sin fallback silencioso).

## Uso rápido

```text
Entrada: cmd_pd=25.0, lectura_sensor=24.0, limite_actuador=100.0
Módulo: taad_eco_wrapper.py
Salida esperada: comando=21.25, saturado=False, modo_seguro=False

