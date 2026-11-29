"""Abre un permiso por un tiempo, lo cierra solo y comprueba que quedó cerrado.

Caso real: los clientes del plan mensual no ven la configuración de su cuenta del CRM (así nadie copia los flujos),
pero para conectar su página de Facebook necesitan entrar ahí. El cliente pide la ventana desde una página, una tarea
programada cada minuto le abre ese permiso por dos horas y, al vencer, se lo vuelve a quitar.

Reglas del patrón:
- El estado vive en un archivo que se escribe completo y se renombra (no queda a medias si se corta la luz).
- Después de cada cambio se vuelve a leer del sistema remoto: que la API diga 200 no prueba que quedó bien.
- Correr la tarea dos veces seguidas no hace nada distinto (idempotente).

`api` es cualquier objeto con leer_permisos(usuario) y poner_permisos(usuario, dict).
"""
import json
import os
import time

ESTADO = "ventanas.json"
HORAS = 2


def _leer():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _guardar(estado):
    tmp = ESTADO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(estado, f, indent=1)
    os.replace(tmp, ESTADO)


def abrir(api, usuario, perfil_cerrado, ahora=None):
    ahora = time.time() if ahora is None else ahora
    estado = _leer()
    if usuario in estado and estado[usuario] > ahora:          # ya estaba abierta: se alarga, no se repite el cambio
        estado[usuario] = ahora + HORAS * 3600
        _guardar(estado)
        return "alargada"
    api.poner_permisos(usuario, dict(perfil_cerrado, configuracion=True))
    if not api.leer_permisos(usuario).get("configuracion"):
        return "no quedó abierta"
    estado[usuario] = ahora + HORAS * 3600
    _guardar(estado)
    return "abierta"


def cerrar_vencidas(api, perfil_cerrado, ahora=None):
    ahora = time.time() if ahora is None else ahora
    estado, cerradas = _leer(), []
    for usuario, hasta in list(estado.items()):
        if hasta > ahora:
            continue
        api.poner_permisos(usuario, perfil_cerrado)
        if not api.leer_permisos(usuario).get("configuracion"):
            del estado[usuario]
            cerradas.append(usuario)
    _guardar(estado)
    return cerradas


if __name__ == "__main__":
    class ApiFalsa:
        def __init__(self):
            self.p = {}

        def poner_permisos(self, u, d):
            self.p[u] = dict(d)

        def leer_permisos(self, u):
            return self.p.get(u, {})

    api, cerrado = ApiFalsa(), {"configuracion": False, "contactos": True}
    print(abrir(api, "u1", cerrado, ahora=0))                      # abierta
    print(cerrar_vencidas(api, cerrado, ahora=1))                  # [] todavía no vence
    print(cerrar_vencidas(api, cerrado, ahora=HORAS * 3600 + 1))   # ['u1']
    os.remove(ESTADO)
