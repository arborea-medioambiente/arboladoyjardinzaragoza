#!/usr/bin/env python3
"""Avisa a Bing (y a los demás buscadores de IndexNow) de que las páginas han cambiado.

Uso, después de publicar (cuando GitHub Pages ya sirve la versión nueva):

    python herramientas/avisar_buscadores.py

Manda todas las direcciones de sitemap.xml. Bing es de donde sacan las respuestas
ChatGPT y Copilot. La clave es el fichero <clave>.txt de la raíz de la web: no
borrarlo ni cambiarlo, o Bing dejará de aceptar los avisos.
"""
import json
import re
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HOST = "arboladoyjardinzaragoza.es"
clave = next(f.stem for f in RAIZ.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", f.stem))
urls = re.findall(r"<loc>(.*?)</loc>", (RAIZ / "sitemap.xml").read_text(encoding="utf-8"))
datos = json.dumps({"host": HOST, "key": clave, "keyLocation": f"https://{HOST}/{clave}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=datos,
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(f"IndexNow: respuesta {r.status} para {len(urls)} páginas (200 o 202 = aceptado)")
