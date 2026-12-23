# 001. SQLite para el CRM interno

**Estado:** aceptada, en uso desde agosto de 2026

## Contexto

El CRM lo usan pocas personas, corre en un solo servidor y lo leen decenas de tareas programadas. Montar un servidor de base de datos agregaba algo más que cuidar, respaldar y actualizar.

## Decisión

SQLite en modo WAL, para que las tareas lean mientras otra escribe. La ruta de la base se pasa siempre completa.

## Consecuencias

- Más fácil: la copia es un archivo, las pruebas usan una base temporal y no hay usuarios ni puertos.
- Más difícil: dos servidores no pueden escribir a la vez. Si algún día hace falta, toca migrar.
- Lección: SQLite crea el archivo si no lo encuentra. Una ruta incompleta creó una base vacía y el programa siguió como si nada.

## Cómo se vigila

Una copia sale cada noche a otro proveedor, y el simulacro trimestral la abre y la usa ([002](002-copia-que-se-restaura.md)).
