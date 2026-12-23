# 006. Todo robot nace en ensayo

**Estado:** aceptada

## Contexto

Un robot nuevo le escribió a una persona a la hora equivocada. El horario estaba en la cabeza de alguien y no en el código.

## Decisión

El modo por defecto calcula y registra sin mandar nada. El horario, el número desde el que escribe y el tope viven en un archivo de política. Prenderlo es cambiar una palabra, y apagarlo también.

## Consecuencias

- Más fácil: revisar lo que habría salido antes de que salga.
- Más difícil: hay que acordarse de prenderlo.
- Cada envío queda en una tabla y se marca antes de mandar: si el proceso se cae a mitad, no sale dos veces.

## Cómo se vigila

La base común ([robot-base](https://github.com/SantiagoAgudelo369/robot-base)) no deja enviar sin política.
