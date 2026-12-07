# Sistemas en producción, por Jeremy Agudelo

Backend e integraciones con IA. Python, APIs, bases de datos, WhatsApp, CRMs, webhooks, pagos y agentes.
Antioquia, Colombia. Trabajo remoto.

Todo lo de esta página está corriendo hoy en Chispa, la agencia de adquisición de clientes para firmas de abogados
en Colombia donde llevo la parte técnica. Las cifras son medidas, con su fecha. No hay nombres de clientes ni código
de ellos: aquí está cómo funciona cada sistema y tres piezas de código de ejemplo escritas para mostrar el patrón.

*English: how the production systems I built work (WhatsApp agent, AI review of sales calls, recurring payments,
outbound email, CRM operations), with measured numbers and three runnable Python examples.*

**Cómo trabajo.** Uso IA (Claude Code) como herramienta principal: yo diseño la solución, la IA me ayuda a escribir el
código, y yo lo pruebo, lo pongo en producción y lo mantengo. Lo que sale mal lo arreglo de raíz y queda vigilado por
código.

## 1. Agente de WhatsApp que califica y agenda

Una persona llena un formulario o escribe por WhatsApp. El agente le responde en segundos, le hace las preguntas que
descartan a quien no califica, le ofrece horarios reales de la agenda del abogado y deja la cita creada en el CRM.
Antes de la cita le confirma por botones y, si no puede, la reprograma.

- **Más de 2.600 personas atendidas y más de 2.000 citas agendadas desde enero de 2026.**
- La conversación corre en la IA del CRM (GoHighLevel). Lo que construí alrededor: los flujos, las plantillas de
  WhatsApp aprobadas por Meta (de utilidad, para que no las frene el tope de marketing), y los webhooks en Python que
  evitan citas duplicadas, vigilan que el bot no prometa lo que no puede y reparan lo que se descuadra.

## 2. El Juez: IA que revisa las consultas de venta

Las reuniones de venta de cada despacho se graban. El sistema las transcribe, arma un informe de cada consulta y deja
que el abogado le pregunte a la IA sobre sus propias consultas: "¿qué error repito más?", "¿por qué no cerré la de
ayer?". Responde con lo que pasó en cada una.

- **22 despachos con acceso y más de 140 consultas analizadas** (28-nov-2026).
- Lo que encontró: en 117 consultas de 12 despachos (24-nov-2026), en 9 de ellos el error que más se repite es
  explicar la ley antes de terminar el diagnóstico de la persona.
- Entrada por correo y una llave por dispositivo, para que un despacho nunca vea las consultas de otro.

## 3. Testigo de consultas

Un robot entra a la reunión de Google Meet, la graba y decide si de verdad hubo consulta con el cliente, porque de eso
depende el cobro. Separa las voces desde el audio y reconoce a cada persona por su huella de voz (modelo CAM++, umbral
0,80), porque los tiempos que da Meet no alcanzan para saber quién habló.

- **15 negocios** usándolo.

## 4. Cobro recurrente con Wompi

Compra en una sola página: el cliente paga el primer mes, la tarjeta queda guardada como fuente de pago y los meses
siguientes se cobran solos. Si un pago no entra, la cuenta se suspende a los tres días y se reactiva sola al pagar.

- Tokenización de la tarjeta en el navegador, firma de integridad, eventos de Wompi con verificación de firma (ver
  `ejemplos/verificar_evento_pago.py`), constancia de aceptación de términos y cuenta de cobro en PDF por cada pago.
- Probado con 51 casos simulados antes de abrirlo (27-nov-2026).

## 5. Correo saliente propio con verificación de buzones

Campañas de correo desde un buzón de Google (para caer en Principal), con horario, tope diario y secuencia de tres
correos. Antes de cada envío pregunta al servidor de correo si el buzón existe (ver `ejemplos/buzon_existe.py`), lee
los rebotes, respeta las bajas y frena a quien ya es cliente.

- **378 correos enviados el 27-nov-2026 sin un solo fallo de envío**; los buzones inexistentes se detectaron antes.

## 6. Operación de decenas de cuentas de CRM

Cada cliente nuevo nace de una plantilla neutra, así que su cuenta arranca completa sin armar nada a mano. Por la API se manejan
permisos (un candado para el plan mensual y una ventana temporal de dos horas para que el cliente conecte su Facebook
sin ver lo demás, ver `ejemplos/ventana_temporal.py`), modo mantenimiento para cambiar datos sin disparar mensajes a
personas reales, y un revisor que cada noche busca datos de un cliente metidos en la cuenta de otro.

## Infraestructura

- Servidor Linux con **195 tareas programadas en systemd** que se reparan solas y avisan si algo falla.
- CRM interno en FastAPI y SQLite; servicios en Python con su propio servidor HTTP cuando no hace falta más.
- Playwright para las pantallas que no tienen API.
- IA local en la GPU del PC (transcripción con faster-whisper, voz con OmniVoice) cuando no conviene pagar una API.

```mermaid
flowchart LR
  A[Anuncio o formulario] --> B[Agente de WhatsApp]
  B -->|califica y agenda| C[(CRM)]
  C --> D[Reunión de venta]
  D --> E[Testigo: graba y separa voces]
  E --> F[El Juez: informe y preguntas]
  C --> G[Cobro recurrente con Wompi]
  H[Webhooks y tareas en Python] --- B
  H --- C
  H --- G
```

## Ejemplos de código

Escritos para esta página, con el mismo patrón que uso en producción:

- `ejemplos/verificar_evento_pago.py`: verifica la firma de un evento de pago antes de creerle.
- `ejemplos/buzon_existe.py`: pregunta a cada servidor de correo si un buzón existe, agrupando por dominio.
- `ejemplos/ventana_temporal.py`: abre un permiso por un tiempo, lo cierra solo y comprueba que quedó cerrado.

### Correr los ejemplos

Python 3.10 o más nuevo. Dos de los tres solo usan la librería estándar y traen una prueba al final:

```bash
git clone https://github.com/SantiagoAgudelo369/sistemas-en-produccion
cd sistemas-en-produccion/ejemplos
python verificar_evento_pago.py      # (True, 'ok') y luego (False, 'la firma no coincide')
python ventana_temporal.py           # abre la ventana, la cierra al vencer y comprueba
```

`buzon_existe.py` necesita `dnspython` y salida al puerto 25, que muchas redes de hogar bloquean:

```bash
pip install dnspython
python buzon_existe.py ana@gmail.com luis@hotmail.com
```

## Licencia

El código de `ejemplos/` va con licencia MIT (archivo LICENSE).

Contacto: [LinkedIn](https://www.linkedin.com/in/jeremy-santiago-agudelo-fl%C3%B3rez-772988423/)
