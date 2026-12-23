# 004. Primero código, la IA al final

**Estado:** aceptada

## Contexto

Varios robots le preguntaban a un modelo cosas que una expresión regular o una tabla resolvían. Salía lento, gastaba y contestaba distinto cada vez.

## Decisión

Antes de llamar a un modelo se recorre una lista: dato o cálculo, reglas, tabla de palabras, parecido por significado con un modelo local, plantilla. Solo lo que sobra va a la IA, en lote, con caché y tope diario, y su respuesta la valida el código.

## Consecuencias

- Más fácil: explicar por qué pasó algo y probarlo.
- Más difícil: escribir y mantener las reglas.
- Cada robot registra si resolvió por código o por IA. Con ese dato se decide cuál convertir.

## Cómo se vigila

La puerta única por donde pasan los robots guarda cada llamada con el nombre de quien la hizo.
