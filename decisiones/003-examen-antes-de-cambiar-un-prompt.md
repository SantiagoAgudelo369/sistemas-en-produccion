# 003. Ningún cambio de la IA sale sin examen

**Estado:** aceptada

## Contexto

Las instrucciones se corregían mirando dos o tres conversaciones. Con tres conversaciones casi todo se ve bien.

## Decisión

Se guardan casos reales con la respuesta que debió dar la IA. Cada cambio los presenta. Si baja la nota, se devuelve solo ese cambio.

## Consecuencias

- Más fácil: arreglar un caso sin miedo a dañar otro.
- Más difícil: guardar y mantener los casos, y quitarles los datos personales.
- Un error que aparece en producción entra como caso nuevo, así no vuelve dos veces.

## Cómo se vigila

El examen corre en cada cambio y también una vez al día, por si cambió el modelo.
