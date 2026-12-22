#!/usr/bin/env python3
"""On-ramp automatico: webhook do banco -> XMR -> wallet fria.
Skeleton: preencher as chaves/APIs. Log minimo, sem IP/timestamp de entrada."""
import json, time
from http.server import BaseHTTPRequestHandler, HTTPServer

LIMIAR = 10000.0  # R$ minimo para disparar
WALLET_FRIA_XMR = "SEU_ENDERECO_XMR"
EXCHANGE_KEY = "SUA_CHAVE_EXCHANGE"

def comprar_xmr(valor_brl: float):
    # TODO: chamada a API da exchange sem KYC (buy XMR com BRL)
    print(f"[onramp] comprando XMR ~ R$ {valor_brl:.2f}")

def sweep_para_fria():
    # TODO: transferir XMR -> WALLET_FRIA_XMR
    print(f"[onramp] sweep -> {WALLET_FRIA_XMR[:12]}...")

class H(BaseHTTPRequestHandler):
    def do_POST(self):
        corpo = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        valor = float(corpo.get("valor", 0))
        if valor >= LIMIAR:
            time.sleep(3600 * 4)  # 4h de espera quebra correlacao Pix->compra
            comprar_xmr(valor)
            sweep_para_fria()
        self.send_response(200); self.end_headers()

if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8777), H).serve_forever()
