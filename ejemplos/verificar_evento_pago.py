"""Verifica la firma de un evento de pago antes de creerle.

Una pasarela (Wompi, en este caso) manda a nuestro webhook un aviso de "pago aprobado". Cualquiera que conozca la URL
podría mandar ese mismo JSON, así que el evento solo vale si su firma coincide con la que calculamos nosotros con el
secreto de eventos. Wompi firma así: concatena los valores de las propiedades que indica `signature.properties`, el
`timestamp` y el secreto, y saca el SHA-256.

Uso:  verificar(evento_dict, secreto) -> (ok, motivo)
"""
import hashlib
import hmac
import time

TOLERANCIA_S = 6 * 3600   # un evento muy viejo se rechaza aunque la firma esté bien (evita reenvíos)


def _valor(evento, ruta):
    """'transaction.amount_in_cents' -> evento['data']['transaction']['amount_in_cents']"""
    actual = evento.get("data", {})
    for parte in ruta.split("."):
        if not isinstance(actual, dict) or parte not in actual:
            raise KeyError(ruta)
        actual = actual[parte]
    return str(actual)


def verificar(evento, secreto, ahora=None):
    firma = evento.get("signature") or {}
    props, recibida, ts = firma.get("properties"), firma.get("checksum"), evento.get("timestamp")
    if not props or not recibida or ts is None:
        return False, "evento sin firma completa"
    try:
        base = "".join(_valor(evento, p) for p in props) + str(ts) + secreto
    except KeyError as falta:
        return False, "falta la propiedad firmada %s" % falta
    calculada = hashlib.sha256(base.encode("utf-8")).hexdigest()
    if not hmac.compare_digest(calculada, str(recibida).lower()):    # comparación en tiempo constante
        return False, "la firma no coincide"
    if abs((ahora or time.time()) - int(ts)) > TOLERANCIA_S:
        return False, "evento demasiado viejo"
    return True, "ok"


if __name__ == "__main__":
    secreto = "secreto_de_prueba"
    ev = {"data": {"transaction": {"id": "tx-1", "status": "APPROVED", "amount_in_cents": 420000}},
          "timestamp": int(time.time()),
          "signature": {"properties": ["transaction.id", "transaction.status", "transaction.amount_in_cents"]}}
    base = "tx-1APPROVED420000" + str(ev["timestamp"]) + secreto
    ev["signature"]["checksum"] = hashlib.sha256(base.encode()).hexdigest()
    print(verificar(ev, secreto))                                  # (True, 'ok')
    ev["data"]["transaction"]["amount_in_cents"] = 100
    print(verificar(ev, secreto))                                  # (False, 'la firma no coincide')
