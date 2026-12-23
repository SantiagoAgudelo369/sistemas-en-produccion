# 005. Turno con vencimiento entre dos computadores

**Estado:** aceptada

## Contexto

El segundo equipo tomaba el trabajo cuando el primero dejaba de dar señales. Si el primero seguía vivo pero sin red, los dos publicaban lo mismo.

## Decisión

El turno vive en el servidor y vence a los 12 minutos si no se renueva. Quien no lo tiene, no trabaja.

## Consecuencias

- Más fácil: apagar un equipo sin avisar.
- Más difícil: todo trabajo que publica tiene que pedir turno, sin excepciones.
- Queda un caso raro: un equipo pide turno, se duerme a mitad y despierta cuando ya venció. La versión abierta lo cierra con un número que solo sube: quien publica muestra el suyo y uno viejo no pasa.
- Hay hasta 12 minutos sin nadie trabajando. Para publicar contenido se acepta; para cobrar no se usaría.

## Cómo se vigila

Una prueba deja vencer el turno y comprueba quién lo toma. El número está probado en [turno-entre-equipos](https://github.com/SantiagoAgudelo369/turno-entre-equipos).
