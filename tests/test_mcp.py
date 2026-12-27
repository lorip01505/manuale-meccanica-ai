"""Server MCP provato come farebbe un client: processo separato, un messaggio JSON per riga."""

import json
import subprocess
import sys
import unittest

from comune import PROGRAMMA

META = {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "prova", "version": "1"}}


def dialogo(messaggi, lingua="it"):
    """Manda i messaggi al server e restituisce le risposte."""
    ingresso = "".join((voce if isinstance(voce, str) else json.dumps(voce, ensure_ascii=False)) + "\n" for voce in messaggi)
    esito = subprocess.run(
        [sys.executable, str(PROGRAMMA), "mcp", "--lingua", lingua], input=ingresso.encode("utf-8"), capture_output=True, check=True, timeout=120,
    )
    if esito.stderr:
        raise AssertionError(esito.stderr.decode("utf-8", "replace"))
    if b"\r" in esito.stdout:
        raise AssertionError("ritorno a capo di Windows nel flusso MCP")
    return [json.loads(riga) for riga in esito.stdout.decode("utf-8").splitlines()]


def richiesta(identificativo, metodo, **parametri):
    return {"jsonrpc": "2.0", "id": identificativo, "method": metodo, "params": parametri}


def chiamata(identificativo, nome, **argomenti):
    return richiesta(identificativo, "tools/call", name=nome, arguments=argomenti)


class Protocollo(unittest.TestCase):
    def test_apertura_storica(self):
        risposte = dialogo([
            richiesta(1, "initialize", protocolVersion="2025-06-18", capabilities={}, clientInfo={"name": "prova", "version": "1"}),
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            richiesta(2, "tools/list"),
            richiesta(3, "ping"),
        ])
        self.assertEqual([risposta["id"] for risposta in risposte], [1, 2, 3])
        self.assertEqual(risposte[0]["result"]["protocolVersion"], "2025-06-18")
        self.assertIn("tools", risposte[0]["result"]["capabilities"])
        self.assertNotIn("resultType", risposte[1]["result"])
        self.assertEqual([strumento["name"] for strumento in risposte[1]["result"]["tools"]], ["cerca", "quote", "leggi", "comando", "verifica"])

    def test_versione_sconosciuta(self):
        risposta = dialogo([richiesta(1, "initialize", protocolVersion="1999-01-01", capabilities={})])[0]
        self.assertEqual(risposta["result"]["protocolVersion"], "2025-11-25")

    def test_apertura_moderna(self):
        risposte = dialogo([richiesta(1, "server/discover", _meta=META), richiesta(2, "tools/list", _meta=META)], "en")
        self.assertIn("2026-07-28", risposte[0]["result"]["supportedVersions"])
        self.assertEqual(risposte[0]["result"]["resultType"], "complete")
        self.assertEqual([strumento["name"] for strumento in risposte[1]["result"]["tools"]], ["search", "dimensions", "read", "command", "check"])
        self.assertGreater(risposte[1]["result"]["ttlMs"], 0)
        futura = dialogo([richiesta(1, "tools/list", _meta={**META, "io.modelcontextprotocol/protocolVersion": "2099-01-01"})])[0]
        self.assertEqual(futura["error"]["code"], -32022)

    def test_messaggi_sbagliati(self):
        risposte = dialogo(["non è json", {"id": 1}, richiesta(2, "metodo/inesistente"), chiamata(3, "strumento-inesistente"), {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": []}, []])
        self.assertEqual([risposta["error"]["code"] for risposta in risposte[:4]], [-32700, -32600, -32601, -32602])


class Strumenti(unittest.TestCase):
    def risposta_di(self, nome, lingua="it", errore=False, **argomenti):
        risposta = dialogo([chiamata(1, nome, **argomenti)], lingua)[0]["result"]
        self.assertEqual(risposta["isError"], errore)
        return risposta["content"][0]["text"]

    def test_cerca(self):
        self.assertIn("coppia max 24.6 N·m", self.risposta_di("cerca", domanda="quanto stringo una vite M8 8.8"))
        self.assertIn("max torque 24.6 N·m", self.risposta_di("search", "en", question="how tight for M8 8.8"))
        self.assertTrue(self.risposta_di("cerca", domanda="-20 °C dilatazione alluminio"))
        self.assertTrue(self.risposta_di("cerca", domanda=""))

    def test_leggi(self):
        self.assertIn("L10", self.risposta_di("leggi", id="cuscinetti", paragrafo="durata"))
        self.assertIn("inesistente", self.risposta_di("leggi", errore=True, id="boh"))

    def test_comando(self):
        self.assertIn("gioco da 7 a 41", self.risposta_di("comando", riga="tolleranza 25 H7/g6"))
        self.assertIn("deflection", self.risposta_di("command", "en", line="calc beam case=cantilever-end F=100 L=300 section=tube:30x2"))
        for vietato in ("installa", "aggiorna-norme", "indicizza", "mcp", "verifica file.md", ""):
            self.assertIn("comandi ammessi", self.risposta_di("comando", errore=True, riga=vietato))

    def test_quote_per_il_cad(self):
        risposte = dialogo([
            chiamata(1, "dimensions", features="bearing-seat 6204, screw-hole M5 socket"),
            chiamata(2, "quote", elementi="foro-vite M5", misurate={"clearance_hole": 5.5, "counterbore_diameter": 8.5}),
            chiamata(3, "quote", elementi=""), chiamata(4, "quote", elementi="foro-vite M5", misurate={"pippo": 1}),
        ])
        elementi = risposte[0]["result"]["structuredContent"]["features"]
        self.assertEqual(elementi[0]["dimensions"]["housing_diameter"], {"value": 47.0, "class": "H7", "upper": 0.025, "lower": 0.0})
        self.assertEqual(elementi[1]["dimensions"]["counterbore_diameter"]["value"], 10.0)
        self.assertIn("housing diameter = 47 H7", risposte[0]["result"]["content"][0]["text"])
        self.assertEqual([voce["ok"] for voce in risposte[1]["result"]["structuredContent"]["comparison"]], [True, False])
        self.assertIn("DA RIVEDERE", risposte[1]["result"]["content"][0]["text"])
        self.assertIn("sede-cuscinetto", risposte[2]["result"]["content"][0]["text"])
        self.assertTrue(risposte[3]["result"]["isError"])

    def test_verifica(self):
        testo = self.risposta_di("verifica", testo="Ø25 H7 = +0,025/0 e rugosità ISO 1302")
        self.assertIn("ERRORE", testo)
        self.assertIn("AVVISO", testo)
        self.assertIn("ERROR", self.risposta_di("check", "en", text="Ø25 H7 = +0.025/0"))

    def test_la_lingua_non_resta_quella_della_chiamata_prima(self):
        risposte = dialogo([chiamata(1, "search", question="M8 8.8"), richiesta(2, "tools/list"), chiamata(3, "cerca", domanda="M8 8.8")])
        self.assertEqual(risposte[1]["result"]["tools"][0]["name"], "cerca")
        self.assertIn("coppia max", risposte[2]["result"]["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
