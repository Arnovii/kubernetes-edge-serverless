# proxy.py
from flask import Flask, request, Response
import requests
import os
import base64

app = Flask(__name__)

# AJUSTA ESTO
GATEWAY = "http://127.0.0.1:8080"      # gateway con port-forward
USER = "admin"
PASS = "5q3Q2FKwp0xk"                # reemplaza aquí

AUTH_HEADER = "Basic " + base64.b64encode(f"{USER}:{PASS}".encode()).decode()

# Reenvía POST a /function/temp-state y agrega cabeceras CORS
@app.route("/function/temp-state", methods=["POST", "OPTIONS"])
def proxy_temp_state():
    # Preflight
    if request.method == "OPTIONS":
        resp = Response()
        resp.headers["Access-Control-Allow-Origin"] = "*"
        resp.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        resp.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        return resp

    # Reenvío real
    url = f"{GATEWAY}/function/temp-state"
    headers = {"Content-Type":"application/json", "Authorization": AUTH_HEADER}
    r = requests.post(url, headers=headers, data=request.get_data())
    # construir respuesta al navegador con CORS
    resp = Response(r.content, status=r.status_code, content_type=r.headers.get("Content-Type","application/json"))
    resp.headers["Access-Control-Allow-Origin"] = "*"   # o restringe a tu origen
    resp.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    return resp

if __name__ == "__main__":
    # puerto 5000 por defecto
    app.run(host="127.0.0.1", port=5000, debug=False)
