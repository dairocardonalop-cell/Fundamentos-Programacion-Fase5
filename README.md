# Reabastecimiento de inventario

Fundamentos de Programación (213022) · Fase 5 – Evaluación Final POA

Solución del problema 3 del Anexo 4. El programa procesa una matriz de seis artículos, compara sus existencias actuales con el mínimo requerido y determina la cantidad exacta de unidades por solicitar.

## Código fuente

`Problema_03_Dairo_Cardona_Lopez.py`

El programa utiliza Python 3 y no requiere paquetes externos.

## Ejecución

```bash
python Problema_03_Dairo_Cardona_Lopez.py
```

## Resultado

| Artículo | Stock actual | Stock mínimo | Cantidad a pedir |
| --- | ---: | ---: | ---: |
| Tornillos | 12 | 30 | 18 |
| Tuercas | 45 | 30 | 0 |
| Arandelas | 20 | 20 | 0 |
| Electrodos | 0 | 25 | 25 |
| Discos de corte | 7 | 15 | 8 |
| Guantes de trabajo | 9 | 0 | 0 |

La función `calcular_cantidad_pedir` devuelve la diferencia cuando el stock actual es inferior al mínimo y cero en los demás casos. El procedimiento `generar_informe` recorre y valida la matriz, conserva la continuidad del procesamiento ante registros inválidos y muestra las cantidades por artículo.
