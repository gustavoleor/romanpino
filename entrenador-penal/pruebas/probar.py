"""Pruebas sin IA ni micrófono:  python pruebas/probar.py"""
import http.client, json, os, sys, tempfile, threading, time, unittest
from pathlib import Path
os.environ["ENTRENADOR_DATOS"] = tempfile.mkdtemp(); os.environ["ENTRENADOR_PUERTO"] = "8799"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import servidor  # noqa: E402
from motor import ia, nucleo as nu, texto as tx  # noqa: E402

LARGO = "Señores jueces, el hecho ocurrió de noche y la víctima describió el arma. "


def pedir(met, ruta, d=None, **cab):
    c = http.client.HTTPConnection("127.0.0.1", 8799, timeout=20)
    c.request(met, ruta, d if isinstance(d, bytes) else json.dumps(d) if d is not None else None, cab)
    r = c.getresponse(); b = r.read(); c.close()
    return r.status, (json.loads(b) if "json" in r.getheader("Content-Type", "") else b), r


def terminar(sid):
    for _ in range(100):
        v = pedir("GET", f"/api/sesion/{sid}")[1]
        if v["evaluacion"]["estado"] != "trabajando": return v
        time.sleep(.05)
    raise AssertionError("la evaluación no terminó")


def recorrer(ref="s01", rol=None):
    s = pedir("POST", "/api/sesion", dict(tipo="caso", ref=ref, rol=rol))[1]; u = f"/api/sesion/{s['id']}/avanzar"
    for d in (dict(etapa="problema", texto="No sé si el arma agrava"), dict(etapa="clase"), dict(etapa="teoria", hecho="Hubo un robo con arma", derecho="art 166"), dict(etapa="oral", texto=LARGO * 8, segundos=50), dict(etapa="replica", saltear=True)):
        cod, r, _ = pedir("POST", u, d); assert cod == 200, r
    return terminar(s["id"])


class Contenido(unittest.TestCase):
    def test_programa(self):
        self.assertEqual(len(nu.PROGRAMA), 12)
        partes = [c["parte"] for c in nu.PROGRAMA]; roles = [c["rol"] for c in nu.PROGRAMA]
        self.assertTrue(all(a != b for a, b in zip(partes, partes[1:])) and all(a != b for a, b in zip(roles, roles[1:])))
        for c in nu.PROGRAMA:
            self.assertTrue(all(nu.existe(r) for r in c["fuentes"]), c["id"]); self.assertLessEqual(c["minutos"] + 2, 15)
            citas = tx.buscar_citas(" ".join([c["clase"], c["guion"], *c["fiscal"], *c["defensa"], *c["errores"]]), nu.CORPUS, c["fuentes"])
            self.assertEqual([x for x in citas if x["estado"] == "no"], [], c["id"])


class Texto(unittest.TestCase):
    def test_muletillas(self):
        m = tx.metricas("Eh, bueno, este, el robo, o sea, fue de noche. Este hombre lo vio todo. Mmm, es bueno.", 60)["muletillas"]
        self.assertEqual(m, {"eh": 1, "em / mm": 1, "este…": 1, "o sea": 1, "bueno": 1})

    def test_ritmo_y_pausas(self):
        m = tx.metricas("uno dos tres cuatro " * 30, 60, [dict(p="a", i=0, f=1), dict(p="b", i=3, f=4), dict(p="c", i=4.5, f=5)])
        self.assertEqual((m["ppm"], len(m["pausas"]), m["pausas"][0]["dura"]), (120, 1, 2.0))
        self.assertEqual(tx.metricas("", 0)["puntaje"], 0)

    def test_citas(self):
        e = lambda t, p=(): {c["cita"]: c["estado"] for c in tx.buscar_citas(t, nu.CORPUS, p)}
        self.assertEqual(e("según el artículo 166 del Código Penal", ["cp:166"]), {"art. 166 CP": "ok"})
        self.assertEqual(e("el art. 79 CP"), {"art. 79 CP": "existe"})
        self.assertEqual(e("el art. 999 del Código Penal"), {"art. 999": "no"})
        self.assertEqual(e("Fallos: 111:222"), {"Fallos: 111:222": "no"})
        self.assertIn("no", e("«Pérez, Juan s/ robo» y Zaffaroni, pág. 45").values())
        self.assertEqual(e("arts. 42 y 44 CP", ["cp:42", "cp:44"]), {"art. 42 CP": "ok", "art. 44 CP": "ok"})

    def test_cita_del_alumno(self):
        self.assertTrue(tx.cita_en_texto("la víctima describió el arma", LARGO)); self.assertFalse(tx.cita_en_texto("el acusado confesó todo ante el juez", LARGO))


class App(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        nu.guardar_config(dict(ia="ninguna")); cls.s = servidor.Servidor(("127.0.0.1", 8799), servidor.M)
        threading.Thread(target=cls.s.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls): cls.s.shutdown(); cls.s.server_close()

    def test_no_adelanta_teoria(self):
        c = nu.PROGRAMA[0]; s = pedir("POST", "/api/sesion", dict(tipo="caso", ref="s01"))[1]; u = f"/api/sesion/{s['id']}/avanzar"
        self.assertNotIn("clase", s); self.assertNotIn(c["pregunta"], json.dumps(s, ensure_ascii=False))
        self.assertEqual(pedir("POST", u, dict(etapa="problema", texto="no"))[0], 400)
        self.assertEqual(pedir("POST", u, dict(etapa="oral", texto=LARGO))[1]["etapa"], "problema")  # no se saltea
        v = pedir("POST", u, dict(etapa="problema", texto="el arma que no apareció"))[1]
        self.assertIn("clase", v); t = json.dumps(v, ensure_ascii=False)
        for x in [c["guion"][:60], c["fiscal"][0], c["defensa"][0], c["tribunal"][0]]: self.assertNotIn(x, t)

    def test_sin_ia_se_autoevalua(self):
        v = recorrer(); d = v["devolucion"]; self.assertFalse(d["con_ia"]); self.assertIsNone(d["puntaje"])
        self.assertTrue(v["cierre"]["guion"])
        r = pedir("POST", f"/api/sesion/{v['id']}/autoevaluar", dict(estados=["si"] * len(d["puntos"])))[1]
        self.assertGreater(r["devolucion"]["puntaje"], 80)

    def test_agente_alterna_rol_y_repasa(self):
        def f(ref, p, i, rol="fiscal"): return dict(id=f"x{i}", tipo="caso", ref=ref, rol=rol, titulo=ref, etapa="devolucion", creada=f"2026-01-{i:02}", terminada=f"2026-01-{i:02}", devolucion=dict(puntaje=p, metricas={}, criterios=[]))
        self.assertEqual(nu.siguiente([])["ref"], "s01")
        self.assertEqual(nu.siguiente([f("s01", 40, 1), f("s02", 80, 2), f("s03", 80, 3)])["modo"], "repaso")
        x = nu.siguiente([f(c["id"], 80, i) for i, c in enumerate(nu.PROGRAMA, 1)]); self.assertEqual((x["ref"], x["rol"]), ("s01", "defensor"))

    def test_seguridad(self):
        self.assertEqual(pedir("GET", "/api/inicio", Host="malo.com")[0], 403)
        self.assertEqual(pedir("POST", "/api/config", {}, Origin="http://malo.com")[0], 403)
        for r in ("/../servidor.py", "/%2e%2e/servidor.py", "/..%5cservidor.py"): self.assertEqual(pedir("GET", r)[0], 404)
        self.assertEqual(pedir("GET", "/api/sesion/x/grabacion/..%2f..%2fconfig.json")[0] // 100, 4)
        pedir("POST", "/api/config", dict(nube_clave="secreto-123")); self.assertNotIn("secreto-123", json.dumps(pedir("GET", "/api/estado")[1]))
        self.assertEqual(pedir("POST", "/api/config", dict(ollama_url="http://otro.com"))[0], 400)

    def test_grabacion_con_adelanto(self):
        s = pedir("POST", "/api/sesion", dict(tipo="oratoria", ref="libre"))[1]; u = f"/api/sesion/{s['id']}/grabacion"
        self.assertEqual(pedir("POST", u + "?nombre=x.exe", b"abc")[0], 400)
        a = pedir("POST", u + "?nombre=x.webm&etapa=oral", b"0123456789")[1]["archivo"]
        cod, b, r = pedir("GET", f"{u}/{a}", Range="bytes=2-4"); self.assertEqual((cod, b, r.getheader("Content-Range")), (206, b"234", "bytes 2-4/10"))
        pedir("DELETE", f"/api/sesion/{s['id']}"); self.assertFalse((nu.MIS / "grabaciones" / s["id"]).exists())

    def test_ia_que_inventa(self):
        """Lo que la IA atribuye sin que se haya dicho, o lo que opina de derecho, no llega al usuario."""
        def falsa(cfg, sis, msg, esq=None, *a):
            if "estado" in esq["properties"]:
                c = nu.PROGRAMA[1]
                return dict(estado="si", frases=[1] if c["defensa"][1] in msg or c["errores"][0] in msg else [999])
            return dict(criterios=[dict(n=1, puntaje=99, comentario="Bien sumado el art. 41 bis")], aciertos=["Zaffaroni estaría de acuerdo"], consejo="Leé Fallos: 999:1",
                        reformulaciones=[dict(dijo="el hecho ocurrió de noche", mejor="El acusado planificó con frialdad otro golpe junto a cómplices"), dict(dijo="la víctima describió el arma", mejor="Aplique el art. 80"), dict(dijo="el hecho ocurrió de noche", mejor="Era de noche.")])
        p, e = ia.preguntar, ia.estado; ia.preguntar, ia.estado = falsa, lambda c: dict(lista=True, motivo="", modelos=[])
        try: v = recorrer("s02"); d = v["devolucion"]
        finally: ia.preguntar, ia.estado = p, e
        self.assertTrue(d["con_ia"], d["aviso"]); self.assertEqual([x["estado"] for x in d["puntos"][:3]], ["no", "si", "no"])
        self.assertEqual((d["criterios"][0]["puntaje"], d["criterios"][0]["comentario"], d["consejo"]), (10, "", ""))
        self.assertEqual([x["problema"] for x in d["errores"]], [nu.PROGRAMA[1]["errores"][1]])  # omisión: no habló del segundo golpe; self.assertEqual([x["mejor"] for x in d["reformulaciones"]], ["Era de noche."])
        self.assertEqual({c["cita"] for c in d["citas_ia"]}, {"Zaffaroni"})
        r = pedir("POST", f"/api/sesion/{v['id']}/autoevaluar", dict(estados=["si"] * len(d["puntos"]), errores=[]))[1]["devolucion"]
        self.assertEqual(r["errores"], []); self.assertGreater(r["puntaje"], d["puntaje"])

    def test_objecion_a_sugestivas(self):
        for x in ("¿No es cierto que mintió?", "Usted no lo vio, ¿verdad?", "¿Es cierto que estaba oscuro?", "Había poca luz, ¿no?"): self.assertTrue(nu.RE_SUGESTIVA.search(x), x)
        for x in ("¿A qué distancia estaba?", "¿Qué escribió en el acta?", "¿Cómo era la luz de la cuadra?", "¿Vio el rostro o no lo vio?"): self.assertFalse(nu.RE_SUGESTIVA.search(x), x)

    def test_caso_nuevo_sin_derecho_inventado(self):
        """Con IA local, el derecho de un caso nuevo nunca sale del modelo."""
        hechos = "El 3 de mayo a las 22, en barrio Alberdi, Tomás forcejeó con la oficial Vera cuando ella le pidió el documento. " * 3
        falsa = lambda *a: dict(titulo="Forcejeo en Alberdi", hechos=hechos + "Es una rebelión del artículo 238 ter.", prueba=["Video de un vecino", "Declaración de Vera", "El art. 999 lo prueba"], clase="INVENTADA")
        p, e = ia.preguntar, ia.estado; ia.preguntar, ia.estado = falsa, lambda c: dict(lista=True, motivo="", modelos=[])
        try: c = nu.generar_caso(tema=nu.PRACTICA["temas"][0]["id"])
        finally: ia.preguntar, ia.estado = p, e
        self.assertNotIn("238 ter", c["hechos"]); self.assertEqual(len(c["prueba"]), 2)
        self.assertNotIn("INVENTADA", c["clase"]); self.assertEqual(c["fiscal"], nu.GUIA["fiscal"])

    def test_pistas_del_relato(self):
        for rx, arts in nu.PISTAS:
            for a in nu.re.findall(r"\d+(?: bis)?", arts): self.assertTrue(nu.existe("cp:" + a), a)
        r = nu._pistas("Raúl discutió con Omar. Omar le tiró un ladrillo y Raúl lo empujó. Se quebró la muñeca.")
        self.assertEqual(r, ["cp:89", "cp:90", "cp:91", "cp:34", "cp:35"])
        self.assertEqual(nu._pistas("Me sacó el celular a punta de pistola."), ["cp:164", "cp:166", "cp:167", "cp:162", "cp:163", "cp:189 bis"])
        self.assertEqual(nu._pistas("Vendió un terreno que no era suyo."), [])

    def test_transcripcion_en_dos_pasos(self):
        """El adelanto usa el modelo liviano; si el preciso no carga, se usa el liviano y no se pierde la práctica."""
        from motor import transcriptor as tr
        cfg = dict(voz_final="large-v3-turbo"); real = tr._cargar
        def falla(n):
            if n != tr.VIVO: raise RuntimeError("sin internet")
        try:
            tr._cargar = lambda n: None
            self.assertEqual((tr._elegir(cfg, False), tr._elegir(cfg, True)), (tr.VIVO, "large-v3-turbo"))
            tr._cargar = falla; self.assertEqual(tr._elegir(cfg, True), tr.VIVO)
        finally: tr._cargar = real

    def test_material_propio(self):
        i = pedir("POST", "/api/material?nombre=apunte.txt", "Apunte sobre la prevaricación jurisdiccional estudiada en clase, con ejemplos varios.".encode())[1]["id"]
        self.assertEqual(nu.buscar("prevaricación jurisdiccional apunte", 1)[0]["tipo"], "material")
        pedir("DELETE", f"/api/material/{i}"); self.assertEqual(nu.materiales(), [])


if __name__ == "__main__":
    unittest.main()
