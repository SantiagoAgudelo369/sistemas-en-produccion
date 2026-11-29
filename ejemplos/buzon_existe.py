"""Pregunta a cada servidor de correo si un buzón existe, sin mandar ningún correo.

Antes de una campaña conviene saber qué direcciones rebotarían: cada rebote baja la reputación del buzón que envía.
El protocolo SMTP deja preguntar: se abre la conversación con el servidor del dominio (su registro MX), se dice de quién
viene y para quién va (RCPT TO), y el servidor contesta 250 si lo recibiría o 550 si el buzón no existe. Después se
cancela sin enviar nada.

Detalle que costó un error real: hay que preguntarle a cada dominio por sus propias direcciones. Si se le pregunta a
Gmail por un buzón de Hotmail, Gmail contesta "no existe" aunque exista.

Uso:  preguntar(["ana@gmail.com", "luis@hotmail.com"]) -> {correo: ("existe"|"no_existe"|"duda", detalle)}
Requiere `dnspython` para leer los registros MX.
"""
import re
import smtplib
import time
from collections import defaultdict

import dns.resolver

REMITENTE = "verificacion@midominio.com"
NO_EXISTE = re.compile(r"does not exist|no such user|user unknown|mailbox unavailable|address not found", re.I)


def servidores(dominio):
    try:
        mx = sorted(dns.resolver.resolve(dominio, "MX"), key=lambda r: r.preference)
        return [str(r.exchange).rstrip(".") for r in mx][:2]
    except Exception:  # noqa: BLE001  sin MX no se puede decidir
        return []


def _un_dominio(correos, host):
    out = {}
    try:
        s = smtplib.SMTP(host, 25, timeout=10)
        s.ehlo()
        for c in correos:
            s.mail(REMITENTE)
            codigo, msg = s.rcpt(c)
            texto = msg.decode("utf-8", "replace") if isinstance(msg, bytes) else str(msg)
            if codigo in (250, 251):
                out[c] = ("existe", texto[:120])
            elif 500 <= codigo < 600 and NO_EXISTE.search(texto):
                out[c] = ("no_existe", texto[:120])
            else:
                out[c] = ("duda", "%s %s" % (codigo, texto[:100]))
            s.rset()
            if codigo in (421, 450, 451, 452):     # el servidor pide ir más despacio: lo demás queda en duda
                break
            time.sleep(0.6)
        s.quit()
    except Exception:  # noqa: BLE001  servidor caído o que corta la conversación
        pass
    for c in correos:
        out.setdefault(c, ("duda", "el servidor no contestó"))
    return out


def preguntar(correos):
    por_dominio = defaultdict(list)
    for c in correos:
        por_dominio[c.rsplit("@", 1)[-1].lower()].append(c)
    resultado = {}
    for dominio, lista in por_dominio.items():
        hosts = servidores(dominio)
        resultado.update(_un_dominio(lista, hosts[0]) if hosts else {c: ("duda", "sin servidor de correo") for c in lista})
    return resultado


if __name__ == "__main__":
    import sys
    for correo, (estado, detalle) in preguntar(sys.argv[1:]).items():
        print(correo, estado, detalle)
