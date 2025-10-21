# handler.py (reemplaza el existente)
import json

def _to_text(req):
    """
    Acepta req (str o bytes) y devuelve una cadena sin BOM ni CR/LF.
    Usa 'utf-8-sig' para eliminar cualquier BOM si existe.
    """
    if req is None:
        return ""
    # si vienen bytes, decodificamos usando utf-8-sig (quita BOM)
    if isinstance(req, (bytes, bytearray)):
        try:
            return req.decode("utf-8-sig").strip()
        except Exception:
            return str(req).strip()
    # si es str, forzamos a eliminar BOM si existe
    s = req
    if s.startswith("\ufeff"):
        s = s.lstrip("\ufeff")
    # normalizar
    return s.strip()

def handle(req):
    try:
        raw = _to_text(req)
        if not raw:
            return json.dumps({"error": "no input provided"})

        # intentar parseo JSON
        data = None
        try:
            data = json.loads(raw)
        except Exception:
            # si no es JSON, intentar parsear como número crudo
            try:
                temp_val = float(raw)
                data = {"temp": temp_val}
            except Exception:
                return json.dumps({"error": "invalid input", "input": raw})

        if isinstance(data, dict) and "temp" in data:
            t = float(data["temp"])
        else:
            return json.dumps({"error": "no 'temp' field provided", "input": data})

        if t < 18:
            estado = "FRIO"
        elif t < 28:
            estado = "NORMAL"
        else:
            estado = "CALIENTE"

        return json.dumps({"temp": t, "estado": estado})
    except Exception as e:
        return json.dumps({"error": "exception", "msg": str(e)})
