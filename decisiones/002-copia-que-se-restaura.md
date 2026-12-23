# 002. Una copia vale cuando se ha restaurado

**Estado:** aceptada, simulacro cada trimestre

## Contexto

Había copias diarias y nadie las había usado. En el primer simulacro faltaron cuatro piezas.

## Decisión

La copia se guarda en otro proveedor y cada trimestre se levanta el servidor completo en una máquina vacía, con cronómetro y con la salida a internet cortada para que ningún robot le escriba a nadie.

## Consecuencias

- Más fácil: se sabe en cuánto se vuelve (13 min 58 s) y qué falta.
- Más difícil: el simulacro toma una tarde y hay que cuidar que la copia de prueba no mande mensajes.
- Los programas que necesitan internet no se pueden comprobar así: quedan en una lista aparte.

## Cómo se vigila

El simulacro cuenta cuántas unidades arrancan y se compara con el anterior.
