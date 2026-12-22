"""Datos, memoria, flujo de las sesiones y evaluación."""
import copy, datetime as dt, json, math, os, random, re, secrets, threading
from pathlib import Path
from . import ia, texto as tx

RAIZ = Path(__file__).resolve().parent.parent
MIS = Path(os.environ.get("ENTRENADOR_DATOS") or RAIZ / "mis_datos")
CORPUS = json.loads((RAIZ / "datos/corpus.json").read_text("utf-8"))
PROGRAMA = json.loads((RAIZ / "datos/programa.json").read_text("utf-8"))
PRACTICA = json.loads((RAIZ / "datos/practica.json").read_text("utf-8"))
FALLOS = {f["id"]: f for f in CORPUS["fallos"]}
LIMITE = 15 * 60
RE_ID = re.compile(r"^[a-z0-9-]{3,40}$")
CFG = dict(ia="ollama", ollama_url="http://127.0.0.1:11434", modelo="qwen3.5:4b", contexto=8192,
           nube_url="https://generativelanguage.googleapis.com/v1beta/openai", nube_modelo="", nube_clave="",
           voz_final="large-v3-turbo", nombre="")
CFG_VALIDA = dict(ia={"ollama", "nube", "ninguna"}, voz_final={"small", "medium", "large-v3-turbo"})
candado = threading.RLock()


class Aviso(Exception):
    """Error que se le muestra al usuario tal cual."""


# ---------- archivos ----------
def _leer(p, defecto=None):
    try:
        return json.loads(Path(p).read_text("utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return defecto


def _escribir(p, d):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_suffix(".tmp")
    t.write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8")
    os.replace(t, p)


def config():
    return {**CFG, **(_leer(MIS / "config.json", {}) or {})}


def guardar_config(n):
    with candado:
        c = config()
        for k, v in n.items():
            if k not in CFG or (k == "nube_clave" and not v):
                continue
            if k == "contexto":
                v = max(2048, min(65536, int(v)))
            elif not isinstance(v, str) or len(v) > 400:
                raise Aviso("Hay un ajuste con un valor inválido.")
            elif k in CFG_VALIDA and v not in CFG_VALIDA[k]:
                raise Aviso("Hay un ajuste con un valor inválido.")
            c[k] = v.strip() if isinstance(v, str) else v
        if n.get("borrar_clave"):
            c["nube_clave"] = ""
        if not re.match(r"https?://(127\.0\.0\.1|localhost)(:\d+)?$", c["ollama_url"]):
            raise Aviso("Ollama tiene que estar en esta computadora (127.0.0.1).")
        _escribir(MIS / "config.json", c)
    return config_publica()


def config_publica():
    c = config()
    c["tiene_clave"] = bool(c.pop("nube_clave"))
    return c


# ---------- fuentes ----------
def fuente(ref):
    n, a = ref.split(":", 1)
    if n == "f":
        f = FALLOS[a]
        return dict(ref=ref, tipo="fallo", titulo=f["caratula"], sub=f"{f['tribunal']}, {f['fecha']}. {f['cita']}", texto=f["sintesis"], url=f["url"], url2=f.get("url2"))
    N = CORPUS["normas"][n]
    return dict(ref=ref, tipo="norma", titulo=f"Artículo {a}, {N['nombre'].split(' (')[0]}", corto=f"art. {a} {N['sigla']}", sub="Texto literal", texto=N["arts"][a], url=N["url"])


def existe(ref):
    n, _, a = ref.partition(":")
    return a in FALLOS if n == "f" else a in CORPUS["normas"].get(n, {}).get("arts", {})


_RAIZ = re.compile(r"(amente|aciones|acion|amiento|imiento|adores|ador|idad|ados|adas|ado|ada|idos|idas|ido|ida|ando|iendo|ar|er|ir|es|as|os|a|o|e|s)$")


def _tok(t):
    return [_RAIZ.sub("", w) if len(w) > 4 else w for w in tx.normalizar(t).split() if len(w) > 2 and w not in tx.VACIAS]


# palabras con las que se busca un instituto y que el artículo no usa
ALIAS = {"cp:34": "legítima defensa estado de necesidad inimputabilidad error justificación", "cp:35": "exceso legítima defensa", "cp:42": "tentativa", "cp:43": "desistimiento tentativa", "cp:44": "tentativa pena",
         "cp:45": "coautor coautoría partícipe necesario instigador participación", "cp:46": "partícipe secundario participación", "cp:54": "concurso ideal", "cp:55": "concurso real", "cp:26": "condena condicional ejecución suspenso",
         "cp:40": "determinación pena atenuantes agravantes", "cp:41": "determinación pena atenuantes agravantes", "cp:76 bis": "probation suspensión juicio a prueba", "cp:79": "homicidio simple", "cp:80": "homicidio agravado femicidio género",
         "cp:84 bis": "homicidio culposo tránsito accidente", "cp:94 bis": "lesiones culposas tránsito accidente", "cp:119": "abuso sexual violación", "cp:162": "hurto", "cp:164": "robo", "cp:166": "robo con armas", "cp:172": "estafa",
         "cp:277": "encubrimiento", "cp:67": "prescripción suspensión interrupción", "cp:62": "prescripción", "cppcba:281": "prisión preventiva", "cppcba:281 bis": "prisión preventiva peligro de fuga", "cppcba:281 ter": "prisión preventiva entorpecimiento",
         "cppcba:194": "exclusión probatoria nulidad", "cppcba:203": "allanamiento orden", "cppcba:206": "allanamiento sin orden", "cppcba:360 bis": "probation suspensión proceso a prueba", "cppcba:406": "in dubio pro reo duda"}
_indice = None


def _docs():
    global _indice
    if _indice is None:
        d = []
        for n, N in CORPUS["normas"].items():
            d += [(f"{n}:{a}", _tok(f"articulo {a} " + (ALIAS.get(f"{n}:{a}", "") + " ") * 4 + t)) for a, t in N["arts"].items()]
        d += [("f:" + k, _tok(f["caratula"] + " " + " ".join(f["clave"]) + " " + f["sintesis"])) for k, f in FALLOS.items()]
        for p in sorted((MIS / "biblioteca").glob("*.json")):
            m = _leer(p) or {}
            d += [(f"m:{p.stem}:{i}", _tok(x)) for i, x in enumerate(m.get("partes", []))]
        df = {}
        for _, t in d:
            for w in set(t):
                df[w] = df.get(w, 0) + 1
        _indice = (d, df, sum(len(t) for _, t in d) / len(d))
    return _indice


def buscar(q, limite=20, solo=None):
    docs, df, prom = _docs()
    out = []
    pedidos = {re.sub(r"\s+", " ", m.lower()) for m in re.findall(r"\b\d{1,3}(?:\s*(?:bis|ter|qu[aá]ter))?\b", q, re.I)}
    qs = set(_tok(q))
    for ref, t in docs:
        if solo and not ref.startswith(solo):
            continue
        s = 0
        for w in qs:
            f = t.count(w)
            if f:
                s += math.log(1 + len(docs) / df[w]) * f * 2.2 / (f + 1.2 * (.25 + .75 * len(t) / prom))
        if ref.split(":", 1)[1] in pedidos and not ref.startswith("m:"):
            s += 30 if ref.startswith("cp:") else 20
        if s:
            out.append((s, ref))
    res = []
    for s, ref in sorted(out, reverse=True)[:limite]:
        if ref.startswith("m:"):
            _, mid, i = ref.split(":")
            m = _leer(MIS / "biblioteca" / f"{mid}.json")
            res.append(dict(ref=ref, tipo="material", titulo=m["titulo"], sub="Tu material", texto=m["partes"][int(i)]))
        else:
            res.append(fuente(ref))
    return res


def materiales():
    return [dict(id=p.stem, titulo=m["titulo"], palabras=sum(len(x.split()) for x in m["partes"]), fecha=m["fecha"])
            for p in sorted((MIS / "biblioteca").glob("*.json"), reverse=True) if (m := _leer(p))]


def agregar_material(titulo, texto):
    global _indice
    texto = re.sub(r"[ \t]+", " ", texto).strip()
    if len(texto) < 40:
        raise Aviso("No encontré texto en el archivo. Si es un PDF escaneado, primero hay que pasarlo por un reconocedor de texto (OCR).")
    pal = texto.split(" ")
    partes = [" ".join(pal[i:i + 220]) for i in range(0, len(pal), 180)]
    mid = nuevo_id("mat")
    _escribir(MIS / "biblioteca" / f"{mid}.json", dict(titulo=titulo[:120] or "Sin título", fecha=ahora(), partes=partes))
    _indice = None
    return mid


def borrar_material(mid):
    global _indice
    _id(mid); (MIS / "biblioteca" / f"{mid}.json").unlink(missing_ok=True); _indice = None


# ---------- sesiones ----------
def ahora():
    return dt.datetime.now().isoformat(timespec="seconds")


def nuevo_id(pre):
    return f"{pre}-{dt.datetime.now():%Y%m%d-%H%M%S}-{secrets.token_hex(2)}"


def _id(i):
    if not isinstance(i, str) or not RE_ID.match(i):
        raise Aviso("Identificador inválido.")
    return i


def sesion(sid):
    s = _leer(MIS / "sesiones" / f"{_id(sid)}.json")
    if not s:
        raise Aviso("No encontré esa sesión.")
    return s


def guardar(s):
    with candado:
        _escribir(MIS / "sesiones" / f"{s['id']}.json", s)


def todas():
    return [s for p in sorted((MIS / "sesiones").glob("*.json")) if (s := _leer(p))]


ETAPAS = dict(caso=["problema", "clase", "teoria", "oral", "replica", "devolucion"], oratoria=["oral", "devolucion"], audiencia=["audiencia", "devolucion"])
LIBRE = dict(id="libre", titulo="Práctica libre", area="Práctica libre", minutos=15, consigna="Hablá del tema que quieras o subí una grabación tuya. Al terminar vas a ver la transcripción y las correcciones.", tip="Elegí una idea principal antes de empezar.")


def caso(cid):
    c = next((c for c in PROGRAMA if c["id"] == cid), None) or _leer(MIS / "casos" / f"{_id(cid)}.json")
    if not c:
        raise Aviso("No encontré ese caso.")
    return c


def ejercicio(eid):
    return LIBRE if eid == "libre" else next((o for o in PRACTICA["oratoria"] if o["id"] == eid), None)


def escenario(aid):
    return next((a for a in PRACTICA["audiencias"] if a["id"] == aid), None)


def iniciar(tipo, ref, rol=None):
    s = dict(id=nuevo_id("ses"), tipo=tipo, ref=ref, creada=ahora(), etapa=ETAPAS.get(tipo, [""])[0], respuestas={}, tramos={}, grabaciones=[], terminada=None)
    if tipo == "caso":
        c = caso(ref); s["rol"] = rol if rol in ("fiscal", "defensor") else c["rol"]; s["titulo"] = c["titulo"]
    elif tipo == "oratoria":
        c = ejercicio(ref)
        if not c: raise Aviso("No encontré ese ejercicio.")
        s["rol"] = None; s["titulo"] = c["titulo"]
    elif tipo == "audiencia":
        c = escenario(ref)
        if not c: raise Aviso("No encontré esa audiencia.")
        if not ia.estado(config())["lista"]:
            raise Aviso("El simulador necesita la IA. " + ia.estado(config())["motivo"])
        s["rol"] = rol if rol in c["roles"] else c["roles"][0]
        s["titulo"] = c["titulo"]; s["turnos"] = [dict(de="sala", texto=c["abre"])]; s["usados"] = 0
    else:
        raise Aviso("Tipo de entrenamiento desconocido.")
    guardar(s)
    return s


def puntos(c, rol):
    return c["fiscal" if rol == "fiscal" else "defensa"]


def avanzar(sid, etapa, datos):
    """Recibe la respuesta de la etapa actual y abre la siguiente. Nunca adelanta contenido."""
    with candado:
        s = sesion(sid); orden = ETAPAS[s["tipo"]]
        if s["etapa"] != etapa:
            return s  # doble clic o pestaña vieja: no se saltea nada
        if etapa == "devolucion":
            return s
        txt = str(datos.get("texto", "")).strip()[:60000]
        if etapa == "problema" and len(txt.split()) < 4:
            raise Aviso("Escribí o dictá una respuesta, aunque no estés seguro. Equivocarse acá es parte del entrenamiento.")
        if etapa == "teoria":
            t = {k: str(datos.get(k, "")).strip()[:6000] for k in ("hecho", "derecho", "prueba")}
            if len(" ".join(t.values()).split()) < 6:
                raise Aviso("Completá al menos una idea sobre el hecho, el derecho o la prueba.")
            s["respuestas"]["teoria"] = t
        elif etapa in ("oral", "replica"):
            saltear = etapa == "replica" and datos.get("saltear")
            if len(txt.split()) < 8 and not saltear:
                raise Aviso("Todavía no hay texto para evaluar. Grabá, subí un audio o escribí tu exposición.")
            seg = min(float(datos.get("segundos") or 0), 7200)
            s["respuestas"][etapa] = dict(texto="" if saltear else txt, segundos=seg)
        elif etapa != "clase" and etapa != "audiencia":
            s["respuestas"][etapa] = txt
        if etapa == "audiencia" and not any(t["de"] == "yo" for t in s["turnos"]):
            raise Aviso("Hacé al menos una intervención antes de terminar.")
        s["etapa"] = orden[orden.index(etapa) + 1]
        if s["etapa"] == "replica":
            s["pregunta_tribunal"] = random.choice(caso(s["ref"])["tribunal"])
        guardar(s)
        lanzar = s["etapa"] == "devolucion"
    if lanzar:
        evaluar_en_segundo_plano(sid)
    return s


def agregar_tramo(sid, etapa, r, inicio):
    with candado:
        s = sesion(sid)
        s["tramos"].setdefault(etapa, []).append(dict(inicio=inicio, texto=r["texto"], palabras=r["palabras"], duracion=r["duracion"]))
        s["tramos"][etapa].sort(key=lambda t: t["inicio"])
        guardar(s)


def nombres_del_caso(sid):
    """Nombres propios de los hechos y la prueba, para que la transcripción los escriba bien."""
    s = sesion(sid)
    if s["tipo"] == "oratoria": return ""
    c = caso(s["ref"]) if s["tipo"] == "caso" else escenario(s["ref"])
    t = c["hechos"] + " " + " ".join(c.get("prueba", []))
    ns = re.findall(r"(?<=[a-záéíóúñü,;] )(?:[A-ZÁÉÍÓÚÑ][a-záéíóúñü]{2,})(?: [A-ZÁÉÍÓÚÑ][a-záéíóúñü]{2,})*", t)
    return ", ".join(list(dict.fromkeys(ns))[:25])


def borrar_tramos(sid, etapa):
    with candado:
        s = sesion(sid); s["tramos"].pop(etapa, None); guardar(s)


def vista(s):
    """Lo que ve el usuario: solo lo que corresponde a la etapa en la que está."""
    orden = ETAPAS[s["tipo"]]; paso = orden.index(s["etapa"])
    v = {k: s.get(k) for k in ("id", "tipo", "ref", "titulo", "rol", "etapa", "creada", "terminada", "respuestas", "grabaciones")}
    v.update(etapas=orden, paso=paso)
    if s["tipo"] == "oratoria":
        v["ejercicio"] = ejercicio(s["ref"]); v["minutos"] = v["ejercicio"]["minutos"]
    elif s["tipo"] == "audiencia":
        a = escenario(s["ref"])
        v["escenario"] = dict(hechos=a["hechos"], voz=a["voz"], titulo=a["titulo"]); v["turnos"] = s["turnos"]
        v["usados"] = s["usados"]; v["limite"] = LIMITE; v["pieza"] = PRACTICA["piezas"][a["pieza"]]
        v["fuentes"] = [fuente(r) for r in a["fuentes"]]
    else:
        c = caso(s["ref"]); pieza = PRACTICA["piezas"][c["pieza"]]
        v["caso"] = {k: c.get(k) for k in ("titulo", "parte", "delito", "hechos", "prueba", "generado", "propio")}; v["caso"]["fija"] = bool(c.get("generado") and c["errores"] == GUIA["errores"])
        v["caso"]["pieza"] = pieza["nombre"]
        if paso >= 1:
            v["clase"] = dict(pregunta=c["pregunta"], texto=c["clase"], fuentes=[fuente(r) for r in c["fuentes"]], avisos=c.get("avisos", []))
        if paso >= 3:
            v["pieza"] = pieza; v["minutos"] = c["minutos"]; v["foco"] = foco()
        if paso >= 4:
            v["pregunta_tribunal"] = s.get("pregunta_tribunal"); v["contraparte"] = s.get("contraparte")
        if paso >= 5:
            otro = "defensor" if s["rol"] == "fiscal" else "fiscal"
            v["cierre"] = dict(guion=c["guion"] if s["rol"] == c["rol"] else None, errores=c["errores"], contraparte=puntos(c, otro))
    if s["etapa"] == "devolucion":
        v["evaluacion"] = s.get("evaluacion"); v["devolucion"] = s.get("devolucion")
    return v


# ---------- IA docente ----------
PROFE = ("Sos profesor de derecho penal argentino y entrenador de litigación oral en Córdoba, Argentina. Hablás en español rioplatense, claro, técnico y respetuoso. "
         "Regla absoluta: no inventes artículos, fallos, autores, libros ni páginas. Usá solamente las fuentes que se te dan. Si algo no surge de ellas, decí que hay que verificarlo.")
S, A, N_ = {"type": "string"}, "array", {"type": "integer"}


def _obj(**p):
    return dict(type="object", properties=p, required=list(p))


def _lista(x, a=None, b=None):
    d = dict(type=A, items=x)
    if a is not None: d["minItems"] = a
    if b is not None: d["maxItems"] = b
    return d


def _fuentes_txt(refs, tope=800, total=7000):
    out, n = [], 0
    for r in refs:
        f = fuente(r); t = f"[{f['titulo']}{' — ' + f['sub'] if f['tipo'] == 'fallo' else ''}] {f['texto'][:tope]}"
        n += len(t)
        if n > total: break
        out.append(t)
    return "\n".join(out)


def _limpio(x, tope=900):
    return re.sub(r"\s+", " ", str(x or "")).strip()[:tope]


def _int(x, a, b, defecto):
    try: return max(a, min(b, int(round(float(x)))))
    except (TypeError, ValueError): return defecto


def _contexto(s):
    """Devuelve (contexto para la IA, texto del alumno, puntos, criterios, fuentes)."""
    if s["tipo"] == "oratoria":
        e = ejercicio(s["ref"])
        return f"Ejercicio de expresión oral: {e['titulo']}. Consigna: {e['consigna']}", s["respuestas"]["oral"]["texto"], [], PRACTICA["piezas"]["habla"]["criterios"], []
    if s["tipo"] == "audiencia":
        a = escenario(s["ref"])
        dial = "\n".join(("ALUMNO: " if t["de"] == "yo" else f"{(t.get('quien') or a['voz']).upper()}: ") + t["texto"] for t in s["turnos"])
        return (f"Audiencia simulada: {a['titulo']}. El alumno actúa como {s['rol']}.\nHechos: {a['hechos']}\n\nDiálogo completo:\n{dial}",
                "\n".join(t["texto"] for t in s["turnos"] if t["de"] == "yo"), a["fiscal"] if s["rol"] == "fiscal" else a["defensa"], PRACTICA["piezas"][a["pieza"]]["criterios"], a["fuentes"])
    c = caso(s["ref"])
    r = s["respuestas"]; t = r["oral"]["texto"]
    if r.get("replica", {}).get("texto"):
        t += f"\n\n[Respuesta al tribunal] {r['replica']['texto']}"
    return (f"Caso: {c['titulo']}. El alumno actúa como {s['rol']}. Pieza: {PRACTICA['piezas'][c['pieza']]['nombre']}.\nHechos: {c['hechos']}\nPrueba: {' / '.join(c['prueba'])}\nProblema jurídico central: {c['pregunta']}",
            t, puntos(c, s["rol"]), PRACTICA["piezas"][c["pieza"]]["criterios"], c["fuentes"])


def _palabras_audio(s):
    return [w for e in ("oral", "audiencia") for t in s["tramos"].get(e, []) for w in t["palabras"]]


def _poner(sid, **k):
    with candado:
        s = sesion(sid); s["evaluacion"] = {**(s.get("evaluacion") or {}), **k}; guardar(s)


def puntaje(d):
    """Total por código, no por la IA: cobertura 45, argumentación 30, expresión 25 (se reescala si falta una parte)."""
    partes = []
    if d["puntos"]:
        if any(p["estado"] is None for p in d["puntos"]):
            return None
        partes.append((45, 100 * sum({"si": 1, "parcial": .5, "no": 0}[p["estado"]] for p in d["puntos"]) / len(d["puntos"])))
    if d["criterios"]:
        partes.append((30, 10 * sum(c["puntaje"] for c in d["criterios"]) / len(d["criterios"])))
    partes.append((25, d["metricas"]["puntaje"]))
    # cada error jurídico del caso que se detecta resta cinco puntos
    return max(0, round(sum(p * v for p, v in partes) / sum(p for p, _ in partes)) - 5 * len(d["errores"]))


def evaluar_en_segundo_plano(sid):
    _poner(sid, estado="trabajando", paso="Midiendo ritmo, pausas y muletillas", error="")
    threading.Thread(target=_evaluar, args=(sid,), daemon=True).start()


def _evaluar(sid):
    try:
        s = sesion(sid); cfg = config()
        ctx, texto, pts, crits, refs = _contexto(s)
        if s["tipo"] == "audiencia":
            seg = sum(t.get("segundos", 0) for t in s["turnos"])
            hablado = texto
        else:
            o = s["respuestas"]["oral"]; hablado, seg = o["texto"], o["segundos"]
        # el audio de una audiencia se graba por turnos: las pausas entre turnos no son del alumno
        pal = _palabras_audio(s) if s["tipo"] != "audiencia" else []
        d = dict(metricas=tx.metricas(hablado, seg, pal), puntos=[dict(punto=p, estado=None, cita="") for p in pts], criterios=[], aciertos=[], errores=[],
                 reformulaciones=[], problema="", consejo="", con_ia=False, aviso="")
        propias = texto + " " + " ".join((s["respuestas"].get("teoria") or {}).values())
        d["citas"] = tx.buscar_citas(propias, CORPUS, refs)
        est = ia.estado(cfg)
        if est["lista"]:
            try:
                _con_ia(sid, s, cfg, ctx, texto, pts, crits, refs, d)
                d["con_ia"] = True
            except ia.ErrorIA as e:
                d["aviso"] = f"{e} Te muestro las mediciones y la lista de puntos para que te evalúes vos."
        else:
            d["aviso"] = est["motivo"] + " Te muestro las mediciones y la lista de puntos para que te evalúes vos."
        d["puntaje"] = puntaje(d)
        with candado:
            s = sesion(sid); s["devolucion"] = d; s["terminada"] = s.get("terminada") or ahora()
            s["evaluacion"] = dict(estado="lista"); guardar(s)
    except Exception as e:  # el hilo no puede morir en silencio
        _poner(sid, estado="error", error=f"No se pudo completar la evaluación: {e}")


FORMA = ["Claridad de las frases", "Orden del discurso", "Anuncio de los temas y transiciones", "Fuerza persuasiva", "Apertura y cierre"]


def _con_derecho(x):
    """¿El comentario se mete en cuestiones legales? Un modelo chico se equivoca ahí, así que esos no se muestran."""
    return bool(tx.RE_ART.search(x) or tx.RE_FALLOS.search(x) or re.search(r"\b(art[ií]culos?|inciso|agravante|delito|condena(?:r|rlo|ción)?|atenuante|c[oó]digo|jurisprudencia|doctrina|encuadre|calificaci[oó]n legal|tipo penal)\b", x, re.I))


def _frases(texto):
    """Parte la exposición en frases numeradas: la IA señala números y la cita la arma el código."""
    fr = [f.strip() for f in re.split(r"(?<=[.!?…])\s+|\n+", texto) if len(f.split()) > 1]
    out = []
    for f in fr:  # sin puntuación (habla corrida) se corta cada 30 palabras
        w = f.split()
        out += [" ".join(w[i:i + 30]) for i in range(0, len(w), 30)] if len(w) > 45 else [f]
    return out[:260]


def _detectar(cfg, frases, pts, errs, aviso=lambda n, m: None):
    """Devuelve ([(estado, cita)], [cita o None]) para puntos y errores."""
    num = "\n".join(f"[{i}] {f}" for i, f in enumerate(frases, 1))
    base = f"EXPOSICIÓN DEL ALUMNO, frase por frase (transcripción automática: puede haber palabras mal oídas, interpretalas por el contexto):\n{num}\n\n"
    sis = "Sos un corrector preciso. Decidís si una idea está o no en una exposición oral. Cuenta el sentido, no las palabras exactas. No opinás sobre derecho."
    est = {"type": "string", "enum": ["si", "parcial", "no"]}
    qp = "¿El alumno dijo esto? «{}»\n«frases»: números de las frases que lo contienen (lista vacía si ninguna). «estado»: «si» si está dicho, «parcial» si falta una parte importante, «no» si no aparece."
    qe = "Este sería un error: «{}»\n¿El alumno lo cometió? «frases»: números de las frases donde lo comete (lista vacía si ninguna). «estado»: «si» solo si lo comete de manera evidente; «no» si no lo comete, si es dudoso o si dice lo contrario."
    pedidos = [(p, qp) for p in pts] + [(e, qe) for e in errs]
    if cfg["ia"] == "nube":  # un solo pedido, para no agotar el cupo gratuito
        r = ia.preguntar(cfg, sis, base + "Respondé cada consulta, en orden y con su número «n»:\n\n" + "\n\n".join(f"Consulta {i}. {q.format(x)}" for i, (x, q) in enumerate(pedidos, 1)),
                         _obj(respuestas=_lista(_obj(n=N_, frases=_lista(N_), estado=est), len(pedidos), len(pedidos))), 0, 2000)
        d = {_int(x.get("n"), 0, 999, 0): x for x in r.get("respuestas", []) if isinstance(x, dict)}
        rs = [d.get(i, {}) for i in range(1, len(pedidos) + 1)]
    else:  # local: preguntas chicas con el mismo comienzo, que Ollama reutiliza
        rs = []
        for i, (x, q) in enumerate(pedidos, 1):
            aviso(i, len(pedidos))
            rs.append(ia.preguntar(cfg, sis, base + q.format(x), _obj(frases=_lista(N_, 0, 5), estado=est), 0, 120))
    out = []
    for r in rs:
        ns = [n for n in r.get("frases") or [] if isinstance(n, int) and 1 <= n <= len(frases)]
        e = r.get("estado") if r.get("estado") in ("si", "parcial", "no") else "no"
        out.append((e if ns else "no", " ".join(frases[n - 1] for n in sorted(set(ns))[:3])))
    return [(e, c if e != "no" else "") for e, c in out[:len(pts)]], [c if e == "si" else None for e, c in out[len(pts):]]


def _con_ia(sid, s, cfg, ctx, texto, pts, crits, refs, d):
    """La IA detecta y comenta la forma. Lo jurídico sale siempre de las claves ya escritas del caso."""
    dicho = texto[:14000]
    c = caso(s["ref"]) if s["tipo"] == "caso" else {}
    if pts:
        frases = _frases(dicho.replace("[Respuesta al tribunal] ", ""))
        # errores del caso: solo se consulta por los que tienen palabras que los delatan; las omisiones las ve el código
        errs = []
        for e, g in zip(c.get("errores", []), c.get("detecta", [])) if s["rol"] == c.get("rol") else []:
            if not g: continue
            en = [f for f in frases if re.search(g[1], f, re.I)]
            if g[0] == "falta" and not en: d["errores"].append(dict(dijo="", problema=e))
            elif g[0] == "di" and en: errs.append((e, en))
        ps, es = _detectar(cfg, frases, pts, [e for e, _ in errs], lambda n, m: _poner(sid, paso=f"Buscando los puntos clave en tu exposición ({n} de {m})"))
        for p, (e, cita) in zip(d["puntos"], ps): p.update(estado=e, cita=_limpio(cita, 420))
        d["errores"] += [dict(dijo=_limpio(" ".join(en[:2]), 420), problema=e) for (e, en), cita in zip(errs, es) if cita]
    _poner(sid, paso="Preparando las mejores versiones de tus frases")
    if s["tipo"] == "caso": crits = FORMA
    r = ia.preguntar(cfg, "Sos entrenador de oratoria forense en Argentina. Evaluás SOLO la forma de hablar: claridad, orden, precisión de las palabras y fuerza persuasiva. "
                     "No opinás sobre derecho: no menciones artículos, normas, agravantes ni si la calificación es correcta. Le hablás de vos al alumno, en español rioplatense, con respeto: ni halagos vacíos ni frases hirientes. No critiques números o palabras raras: son fallas de la transcripción.",
                     f"{ctx}\n\nEXPOSICIÓN DEL ALUMNO (transcripción automática; ignorá las palabras mal oídas):\n«{dicho}»\n\n"
                     "- criterios: puntaje de 0 a 10 y un comentario concreto de una o dos frases para cada uno, en este orden: " + "; ".join(f"{i}. {c}" for i, c in enumerate(crits, 1)) + ".\n"
                     "- aciertos: hasta 2 cosas puntuales que hizo bien al hablar.\n"
                     "- reformulaciones: 2 o 3 frases largas, confusas o débiles, copiadas textualmente en «dijo», y en «mejor» la misma idea dicha en voz alta con más claridad y fuerza. Conservá el contenido: no agregues hechos ni derecho.\n"
                     "- consejo: una sola tarea concreta de expresión oral para la próxima práctica.",
                     _obj(criterios=_lista(_obj(n=N_, comentario=S, puntaje=N_), len(crits), len(crits)), aciertos=_lista(S, 0, 2), reformulaciones=_lista(_obj(dijo=S, mejor=S), 0, 3), consejo=S), .3, 1500)
    lista = [c for c in r.get("criterios", []) if isinstance(c, dict)]
    dados = {_int(c.get("n"), 0, 99, 0): c for c in lista}
    if len(dados) < len(crits):  # numeración repetida o desordenada: se toma por posición
        dados = dict(enumerate(lista, 1))
    sin = lambda x: "" if _con_derecho(x) else x
    d["criterios"] = [dict(criterio=c, puntaje=_int(dados.get(i, {}).get("puntaje"), 0, 10, 5), comentario=sin(_limpio(dados.get(i, {}).get("comentario")))) for i, c in enumerate(crits, 1)]
    d["aciertos"] = [x for y in r.get("aciertos", []) if (x := sin(_limpio(y, 400)))][:2]
    for x in r.get("reformulaciones", []):
        if not isinstance(x, dict): continue
        dijo, mejor = (_limpio(x.get(k), 500).strip('"«»“” ') for k in ("dijo", "mejor"))
        base, nueva = set(_tok(dijo)), set(_tok(mejor))
        if len(nueva - base) > max(3, .6 * len(nueva)): continue  # agregó contenido en vez de mejorar la frase
        nuevos = set(re.findall(r"\d+", mejor)) - set(re.findall(r"\d+", dijo))
        if mejor and not nuevos and tx.cita_en_texto(dijo, texto) and tx.normalizar(dijo) != tx.normalizar(mejor) and not (_con_derecho(mejor) and not _con_derecho(dijo)):
            d["reformulaciones"].append(dict(dijo=dijo, mejor=mejor))
    d["consejo"] = sin(_limpio(r.get("consejo")))
    propio = " ".join([c["comentario"] for c in d["criterios"]] + d["aciertos"] + [x["mejor"] for x in d["reformulaciones"]] + [d["consejo"]])
    d["citas_ia"] = [c for c in tx.buscar_citas(propio, CORPUS, refs) if c["estado"] == "no"]


def autoevaluar(sid, estados, errores=None):
    with candado:
        s = sesion(sid); d = s.get("devolucion")
        if not d: raise Aviso("Todavía no hay una devolución.")
        if errores is not None:  # el usuario descarta un error que la IA marcó mal
            d["errores"] = [e for i, e in enumerate(d["errores"]) if i in errores]
        for p, e in zip(d["puntos"], estados):
            if e != p["estado"]: p["cita"] = ""
            p["estado"] = e if e in ("si", "parcial", "no") else None
        d["puntaje"] = puntaje(d); s["autoeval"] = True; guardar(s)
    return s


def replica_ia(sid):
    s = sesion(sid)
    if s["etapa"] != "replica": raise Aviso("La réplica se pide después de exponer.")
    c = caso(s["ref"]); otro = "defensa" if s["rol"] == "fiscal" else "fiscalía"
    t = ia.preguntar(config(), PROFE + f" Ahora actuás como la {otro} en una audiencia.",
                     f"Hechos: {c['hechos']}\nPrueba: {' / '.join(c['prueba'])}\n\nLa otra parte acaba de decir: «{s['respuestas']['oral']['texto'][:9000]}»\n\nContestá en no más de 70 palabras, atacando el punto más débil de ese alegato con datos del caso. No cites fallos ni autores. No saludes.", None, .5, 300)
    with candado:
        s = sesion(sid); s["contraparte"] = _limpio(t, 900); guardar(s)
    return s


RE_SUGESTIVA = re.compile(r"no es (?:cierto|verdad)|es (?:cierto|verdad) que|(?:cierto|verdad|correcto|no)\s*\?|o no\s*\?|usted (?:sabe|admite|reconoce) que|(?:confirm|admit|reconoc)[ae] que", re.I)


def turno(sid, txt, segundos):
    txt = str(txt).strip()[:6000]
    if len(txt.split()) < 2: raise Aviso("No llegó ninguna intervención. Grabá o escribí la tuya.")
    s = sesion(sid)
    if s["etapa"] != "audiencia": raise Aviso("Esta audiencia ya terminó.")
    if s["usados"] >= LIMITE: raise Aviso("Se cumplieron los 15 minutos. Cerrá la audiencia para ver la devolución.")
    a = escenario(s["ref"])
    hist = [dict(role="user" if t["de"] == "yo" else "assistant", content=t["texto"]) for t in s["turnos"][-12:]]
    if hist and hist[0]["role"] == "assistant":
        hist.insert(0, dict(role="user", content="(Comienza la audiencia.)"))
    quien = None
    if a["pieza"] in ("interrogatorio", "contraexamen") and RE_SUGESTIVA.search(txt):
        resp = "No ha lugar. La pregunta es sugestiva: contiene la respuesta. Reformule, doctor o doctora."; quien = "Presidente del tribunal"
    else: resp = ia.preguntar(config(), f"Simulás una audiencia penal en Córdoba, Argentina. {a['ia']}\nEl alumno actúa como {s['rol']}. Hechos del caso: {a['hechos']}\n"
                        f"Normas que podés mencionar, y ninguna otra:\n{_fuentes_txt(a['fuentes'], 700, 4000)}\n"
                        "Reglas: no salgas del personaje, no evalúes, no expliques, no inventes fallos ni autores, respetá las fechas, distancias y cantidades de los hechos tal como están escritas, máximo 60 palabras, texto plano para ser leído en voz alta.",
                        hist + [dict(role="user", content=txt)], None, .3, 260)
    resp = _limpio(re.sub(r"[*_#]", "", resp), 900)
    with candado:
        s = sesion(sid)
        seg = max(0, min(float(segundos or 0), LIMITE)) or len(txt.split()) / 2.3
        s["turnos"] += [dict(de="yo", texto=txt, segundos=round(seg, 1)), dict(de="sala", texto=resp, quien=quien)]
        s["usados"] = round(s["usados"] + seg + len(resp.split()) / 2.5); guardar(s)
    return s


def _clases(q, n=2):
    """Las secciones de las clases ya escritas que mejor responden la pregunta."""
    qs, out = set(_tok(q)), []
    for c in PROGRAMA:
        for sec in re.split(r"\n\n(?=## )", c["clase"]):
            tk = _tok(sec + " " + c["titulo"] + " " + c["delito"]); p = sum(min(tk.count(w), 4) for w in qs) / (len(tk) ** .3)
            if p: out.append((p, re.sub(r"\[\[([^\]]+)\]\]", lambda m: fuente(m[1]).get("corto") or fuente(m[1])["titulo"], sec)))
    return [x for _, x in sorted(out, reverse=True)[:n]]


def preguntar_profe(q):
    q = str(q).strip()[:3000]
    if len(q) < 4: raise Aviso("Escribí la pregunta.")
    fs = buscar(q, 4)
    if not fs: raise Aviso("No encontré fuentes en la biblioteca sobre ese tema.")
    r = ia.preguntar(config(), PROFE, "FUENTES:\n" + "\n".join(f"[{f['titulo']}] {f['texto'][:3200]}" for f in fs) + "\n\nAPUNTES DE CLASE YA CONTROLADOS:\n" + "\n\n".join(_clases(q)) +
                     f"\n\nPREGUNTA: {q}\n\nContestá directo, en no más de 180 palabras y en párrafos breves, citando entre paréntesis el artículo o fallo que usás. Los apuntes de clase valen más que tu memoria. Si las fuentes no alcanzan, decilo en una frase.", None, .1, 700)
    return dict(respuesta=r, fuentes=fs, citas=[c for c in tx.buscar_citas(r, CORPUS, [f["ref"] for f in fs]) if c["estado"] == "no"])


# ---------- casos nuevos ----------
GUIA = dict(
    fiscal=["Fija el hecho con día, hora, lugar, autor y acción, antes de calificarlo.", "Relaciona cada afirmación con una prueba concreta del caso.", "Encuadra el hecho en una norma y explica cada elemento del tipo con los hechos.", "Se hace cargo de la prueba o del argumento que favorece a la defensa.", "Formula una petición concreta al tribunal."],
    defensa=["Dice en una frase cuál es la teoría de la defensa.", "Señala qué afirmación de la acusación no tiene prueba suficiente, y por qué.", "Discute con hechos del caso un elemento de la imputación.", "Se hace cargo de la prueba más perjudicial.", "Formula una petición principal concreta y, si corresponde, una subsidiaria."],
    errores=["Calificar antes de describir el hecho.", "Decir «está probado» sin nombrar la prueba.", "Terminar sin una petición concreta."],
    tribunal=["¿Cuál es el punto más débil de su postura y cómo lo responde?", "¿Qué pide en concreto y en qué norma lo funda?"])


# Palabras del relato -> normas para mirar primero. Es una orientación, no una calificación.
PISTAS = [(r"abus[oó]\w* sexual|\bviol(?:ó|aci[oó]n)\b(?! de domicilio)|manose", "119"),
          (r"\bmat(?:ó|ar)\b|muri[oó]|muert|fallec|homicid|asesin", "79 80 81"),
          (r"choc[oó]|atropell|embist|sem[aá]foro|conduc[ií]|manejaba|siniestro vial|accidente de tr[aá]nsito", "94 94 bis 84 bis"),
          (r"golpe|quebr|fractur|herid|hiri[oó]|lesion|lastim|curaci[oó]n|cort[oó] con|empuj", "89 90 91"),
          (r"\brob[oó]\w*|asalt|arrebat|a punta de|encañon", "164 166 167"), (r"hurt|sustra|se llev[oó]|sac[oó] (?:el|la|un|una) (?:celular|tel[eé]fono|billetera|cartera|bici\w*|moto)", "162 163"),
          (r"amenaz|te voy a matar|intimid", "149 bis"), (r"estaf|enga[ñn]|cheque|transferencia|fraud", "172 173"),
          (r"polic[ií]a .{0,60}(?:resisti|forceje|desobede)|(?:resisti|forceje|desobede).{0,60}polic", "237 239"), (r"\barma|rev[oó]lver|pistola|escopeta|municion", "189 bis"),
          (r"\brompi[oó]|dañ[oó]\b|destroz", "183"), (r"entr[oó] (?:a|en) (?:la|su|mi) (?:casa|vivienda|domicilio)|violaci[oó]n de domicilio", "150"), (r"defend|le tir[oó]|atac[oó] primero|empez[oó] primero|agredi[oó] primero", "34 35")]


def _pistas(relato):
    out = []
    for rx, arts in PISTAS:
        if re.search(rx, relato, re.I): out += ["cp:" + a for a in re.findall(r"\d+(?: bis)?", arts)]
    return list(dict.fromkeys(out))


def _clase_segura(refs):
    """Sin dogmática generada: dice el límite, da un método y remite a las clases controladas que usan esas normas."""
    propias = {r for r in refs if r.startswith("cp:")}
    rel = [c for c in PROGRAMA if propias & set(c["fuentes"])][:3]
    return ("## Cómo trabajar este caso\nEste caso no tiene una clase escrita y controlada, y la app no la inventa. Leé las normas de abajo, que son texto literal, y verificá si son las que corresponden.\n\n"
            "Para cada norma, separá los elementos del tipo y poné al lado el hecho que lo cumple y la prueba que lo demuestra. El elemento que quede sin hecho o sin prueba es el punto discutible del caso." +
            ("" if propias else "\n\nNo reconocí en tu relato ninguna figura del Código Penal. Podés volver a crear el caso e indicar los artículos.") +
            ("\n\n## Clases del programa que ayudan\nTratan alguna de estas normas: " + "; ".join(f"«{c['titulo']}» ({c['delito'][0].lower() + c['delito'][1:].rstrip('.')})" for c in rel) + "." if rel else ""))


def _hechos_con_ia(cfg, t, relato):
    if not t:
        r = ia.preguntar(cfg, "Ordenás información. No agregás nada que no esté en el texto y no opinás sobre derecho.", f"RELATO:\n{relato[:9000]}\n\n«titulo»: hasta 7 palabras que describan el hecho. «prueba»: solo los elementos de prueba que el relato menciona (testigos, documentos, objetos, pericias, cámaras).",
                         _obj(titulo=S, prueba=_lista(S, 0, 8)), .1, 500)
        pr = [_limpio(x, 300) for x in r.get("prueba", []) if _limpio(x)]
        return dict(titulo=_limpio(r.get("titulo"), 90) or "Mi caso", prueba=pr or ["La que surja de tu relato."])
    r = ia.preguntar(cfg, "Escribís hechos ficticios para ejercicios. Contás solo qué pasó, en orden cronológico y con frases cortas. Nunca opinás sobre derecho ni nombrás delitos, artículos, penas ni lo que piden las partes.",
                     f"Inventá un hecho ficticio y verosímil en la ciudad de Córdoba para practicar este tema: {t['titulo']}.\nUn solo acusado y un solo hecho. «hechos»: 80 a 130 palabras con fecha, hora, lugar, qué hizo el acusado y cómo intervino la policía. Usá nombres de pila inventados, sin iniciales. "
                     "«prueba»: 4 elementos coherentes con esos hechos; dos perjudican al acusado y dos dejan una duda a su favor. «titulo»: hasta 7 palabras, descriptivo.", _obj(titulo=S, hechos=S, prueba=_lista(S, 4, 4)), .5, 900)
    hechos = " ".join(f for f in re.split(r"(?<=[.!?])\s+", _limpio(r.get("hechos"), 3000)) if not _con_derecho(f))
    pr = [x for y in r.get("prueba", []) if (x := _limpio(y, 300)) and not _con_derecho(x)]
    if len(hechos.split()) < 35 or len(pr) < 2: raise ia.ErrorIA("La IA devolvió un caso incompleto. Probá de nuevo.")
    return dict(titulo=_limpio(r.get("titulo"), 90) or t["titulo"], hechos=hechos, prueba=pr)


def generar_caso(tema=None, relato="", rol="fiscal", pieza="alegato_clausura", articulos=""):
    cfg = config(); propio = bool(relato.strip())
    if pieza not in PRACTICA["piezas"] or pieza in ("habla", "interrogatorio", "contraexamen"): pieza = "alegato_clausura"
    rol = "defensor" if rol == "defensor" else "fiscal"
    t = next((t for t in PRACTICA["temas"] if t["id"] == tema), None)
    if not propio and not t: raise Aviso("Elegí un tema.")
    if propio and len(relato.split()) < 25: raise Aviso("Contá el caso con un poco más de detalle (al menos 25 palabras).")
    if propio:
        pedidos = [r for m in re.findall(tx.NUM, articulos, re.I) if existe(r := "cp:" + re.sub(r"\s+", " ", m.lower()))]
        refs = pedidos or _pistas(relato)[:6]
        refs += [r for r in ("cppcba:193", "cppcba:406") if r not in refs]
    else:
        refs = t["fuentes"] + ["cppcba:193", "cppcba:406"]
    refs = refs[:8]
    base = dict(id=nuevo_id("caso"), rol=rol, pieza=pieza, minutos=8, fuentes=refs, generado=True, propio=propio, creado=ahora(), parte=t["parte"] if t else "Caso propio", delito=t["titulo"] if t else "Caso propio", avisos=[])
    est = ia.estado(cfg)
    if not est["lista"] and not propio: raise Aviso("Para crear un caso nuevo hace falta la IA. " + est["motivo"])
    if not est["lista"] or cfg["ia"] != "nube":
        # Un modelo local chico no puede escribir derecho: a lo sumo aporta hechos y prueba. El resto es fijo o ya controlado.
        c = dict(base, titulo="Mi caso del " + dt.date.today().strftime("%d/%m/%Y"), hechos=relato.strip(), prueba=["La que surja de tu relato."], pregunta="¿Cuál es la cuestión de hecho o de derecho que decide el caso? Definila vos con las normas de abajo.",
                 clase=_clase_segura(refs), fiscal=GUIA["fiscal"], defensa=GUIA["defensa"], errores=GUIA["errores"], tribunal=GUIA["tribunal"], guion="")
        if est["lista"]: c.update(_hechos_con_ia(cfg, t, relato))
        _escribir(MIS / "casos" / f"{c['id']}.json", c)
        return c
    fu = _fuentes_txt(refs, 1400, 9000)
    if propio:
        ficha = dict(hechos=relato.strip())
        ped = f"CASO APORTADO POR EL ALUMNO:\n{relato[:9000]}\n\nArmá la ficha de práctica sin agregar hechos que no estén en el relato. En «prueba» enumerá solo la prueba que el relato menciona."
        esq = _obj(titulo=S, prueba=_lista(S, 1, 8), pregunta=S, tribunal=_lista(S, 2, 2))
    else:
        ficha = {}
        ped = f"Inventá un caso penal FICTICIO y verosímil en Córdoba sobre: {t['titulo']}. Tiene que tener un punto discutible, no una solución obvia. Hechos en 90 a 140 palabras, con fecha, hora y nombres de pila con inicial. Prueba: 4 o 5 elementos, con alguno que favorezca a cada parte."
        esq = _obj(titulo=S, hechos=S, prueba=_lista(S, 4, 5), pregunta=S, tribunal=_lista(S, 2, 2))
    r = ia.preguntar(cfg, PROFE, f"FUENTES PERMITIDAS:\n{fu}\n\n{ped}\n«titulo»: hasta 8 palabras. «pregunta»: el problema jurídico central en una pregunta. «tribunal»: dos preguntas difíciles que haría un juez.", esq, .7 if not propio else .3, 1500)
    c = dict(base, **{k: (_limpio(v, 6000) if isinstance(v, str) else [_limpio(x, 500) for x in v]) for k, v in r.items() if k in esq["properties"]}, **ficha)
    if any(k not in c or not c[k] for k in esq["properties"]): raise ia.ErrorIA("La IA devolvió un caso incompleto. Probá de nuevo.")
    r = ia.preguntar(cfg, PROFE, f"FUENTES PERMITIDAS:\n{fu}\n\nCASO: {c['titulo']}\nHechos: {c['hechos'][:6000]}\nPrueba: {' / '.join(c['prueba'])}\nProblema central: {c['pregunta']}\n\n"
                     "Escribí la clase y la guía de corrección. «clase»: cuatro secciones de 100 a 150 palabras cada una (el problema; las normas aplicables; qué se discute y las dos posturas; cómo se prueba y se argumenta). Citá los artículos por su número y solo los de las fuentes. Si algo es discutido en la doctrina, decilo sin nombrar autores. "
                     "«fiscal» y «defensa»: cinco puntos concretos que cada parte debería decir. «errores»: tres errores frecuentes. «guion»: cuatro frases para abrir el alegato del " + rol + ".",
                     _obj(clase=_lista(_obj(titulo=S, texto=S), 4, 4), fiscal=_lista(S, 5, 5), defensa=_lista(S, 5, 5), errores=_lista(S, 3, 3), guion=S), .4, 3200)
    c["clase"] = "\n\n".join(f"## {_limpio(x.get('titulo'), 120).lstrip('# ')}\n{str(x.get('texto', '')).strip()}" for x in r.get("clase", []) if isinstance(x, dict))
    for k in ("fiscal", "defensa", "errores"): c[k] = [_limpio(x, 400) for x in r.get(k, []) if _limpio(x)]
    c["guion"] = _limpio(r.get("guion"), 1500)
    if not c["clase"] or not c["fiscal"] or not c["defensa"]: raise ia.ErrorIA("La IA devolvió una clase incompleta. Probá de nuevo.")
    c["avisos"] = [x for x in tx.buscar_citas(" ".join([c["clase"], c["guion"], *c["fiscal"], *c["defensa"]]), CORPUS, refs) if x["estado"] == "no"]
    _escribir(MIS / "casos" / f"{c['id']}.json", c)
    return c


def casos_propios():
    return [dict(id=c["id"], titulo=c["titulo"], parte=c["parte"], delito=c["delito"], rol=c["rol"], fecha=c["creado"], propio=c["propio"]) for p in sorted((MIS / "casos").glob("*.json"), reverse=True) if (c := _leer(p))]


# ---------- memoria y programa ----------
def terminadas(ss=None):
    return sorted([s for s in (ss if ss is not None else todas()) if s.get("terminada")], key=lambda s: s["terminada"])


def foco(ss=None):
    """Debilidad principal de las últimas cinco sesiones, para trabajar hoy."""
    ult = [s["devolucion"] for s in terminadas(ss)[-5:]]
    if not ult: return None
    mul = [d["metricas"]["muletillas_por_minuto"] for d in ult if d["metricas"]["muletillas_por_minuto"] is not None]
    ppm = [d["metricas"]["ppm"] for d in ult if d["metricas"]["ppm"]]
    if mul and sum(mul) / len(mul) > 4:
        cu = {}
        for d in ult:
            for k, v in d["metricas"]["muletillas"].items(): cu[k] = cu.get(k, 0) + v
        k = max(cu, key=cu.get)
        return dict(area="Muletillas", texto=f"Reducir muletillas. La que más repetís es «{k}». Cambiala por un silencio de un segundo.")
    if ppm and sum(ppm) / len(ppm) > 165:
        return dict(area="Pausas", texto=f"Bajar la velocidad. Venís hablando a {round(sum(ppm) / len(ppm))} palabras por minuto. Hacé una pausa después de cada idea.")
    if ppm and sum(ppm) / len(ppm) < 100:
        return dict(area="Síntesis", texto=f"Ganar fluidez. Venís hablando a {round(sum(ppm) / len(ppm))} palabras por minuto. Ordená tres ideas antes de empezar.")
    cr = {}
    for d in ult:
        for c in d["criterios"]: cr.setdefault(c["criterio"], []).append(c["puntaje"])
    if cr:
        k = min(cr, key=lambda k: sum(cr[k]) / len(cr[k]))
        if sum(cr[k]) / len(cr[k]) < 7: return dict(area="Argumentación", texto=f"Trabajar «{k}». Es el criterio con menor puntaje en tus últimas prácticas.")
    return dict(area="", texto="Mantener el nivel: buscá una apertura más breve y una petición más concreta.")


def programa(ss=None):
    ss = todas() if ss is None else ss
    hechas = {}
    for s in terminadas(ss):
        if s["tipo"] == "caso": hechas.setdefault(s["ref"], []).append(s)
    return [dict({k: c[k] for k in ("id", "titulo", "parte", "delito", "rol", "minutos")}, pieza=PRACTICA["piezas"][c["pieza"]]["nombre"], veces=len(hechas.get(c["id"], [])),
                 mejor=max((s["devolucion"]["puntaje"] or 0 for s in hechas.get(c["id"], [])), default=None)) for c in PROGRAMA]


def siguiente(ss=None):
    """El agente decide: retomar lo pendiente, repasar lo flojo o seguir el programa."""
    ss = todas() if ss is None else ss
    hace = (dt.datetime.now() - dt.timedelta(days=7)).isoformat()
    pend = [s for s in ss if not s.get("terminada") and s["tipo"] == "caso" and s["creada"] > hace and s["etapa"] != "problema"]
    if pend:
        s = pend[-1]; return dict(modo="retomar", sesion=s["id"], ref=s["ref"], titulo=s["titulo"], rol=s["rol"], motivo="Quedó sin terminar.")
    tc = [s for s in terminadas(ss) if s["tipo"] == "caso" and any(c["id"] == s["ref"] for c in PROGRAMA)]
    for i, s in enumerate(tc):
        p = s["devolucion"]["puntaje"]
        if p is not None and p < 60 and len(tc) - i - 1 >= 2 and not any(z["ref"] == s["ref"] for z in tc[i + 1:]):
            return dict(modo="repaso", ref=s["ref"], titulo=s["titulo"], rol=s["rol"], motivo=f"La primera vez sacaste {p}. Es momento de volver con lo que aprendiste.")
    n = {c["id"]: sum(s["ref"] == c["id"] for s in tc) for c in PROGRAMA}
    # el repaso no adelanta la vuelta: cuenta como máximo una más que el mínimo
    vuelta = min(n.values()); c = next(c for c in PROGRAMA if n[c["id"]] == vuelta)
    rol = c["rol"] if vuelta % 2 == 0 else ("defensor" if c["rol"] == "fiscal" else "fiscal")
    return dict(modo="nuevo", ref=c["id"], titulo=c["titulo"], rol=rol, motivo="Es la próxima sesión de tu programa." if not vuelta else "Segunda vuelta: ahora te toca el rol contrario.")


def inicio():
    ss = todas(); t = terminadas(ss); f = foco(ss); sig = siguiente(ss); c = caso(sig["ref"])
    sig.update(parte=c["parte"], delito=c["delito"], pieza=PRACTICA["piezas"][c["pieza"]]["nombre"], minutos=c["minutos"])
    hechos = {}
    for s in t:
        if s["tipo"] == "oratoria": hechos[s["ref"]] = hechos.get(s["ref"], 0) + 1
    cand = sorted(PRACTICA["oratoria"], key=lambda o: (hechos.get(o["id"], 0), 0 if f and o["area"] == f["area"] else 1))
    dias = {s["terminada"][:10] for s in t}; racha = 0; d = dt.date.today()
    if d.isoformat() not in dias: d -= dt.timedelta(days=1)
    while d.isoformat() in dias: racha += 1; d -= dt.timedelta(days=1)
    pr = programa(ss)
    return dict(nombre=config()["nombre"], siguiente=sig, foco=f, ejercicio=cand[0], racha=racha, sesiones=len(t), hechos=sum(p["veces"] > 0 for p in pr), total=len(pr), programa=pr)


def historial():
    out = []
    for s in reversed(todas()):
        d = s.get("devolucion") or {}
        m = d.get("metricas") or {}
        out.append(dict(id=s["id"], tipo=s["tipo"], titulo=s["titulo"], rol=s.get("rol"), fecha=s.get("terminada") or s["creada"], terminada=bool(s.get("terminada")), puntaje=d.get("puntaje"), ppm=m.get("ppm"), mul=m.get("muletillas_por_minuto"), grabaciones=len(s["grabaciones"])))
    return out


def borrar_sesion(sid):
    import shutil
    with candado:
        sesion(sid)
        shutil.rmtree(MIS / "grabaciones" / sid, ignore_errors=True)
        (MIS / "sesiones" / f"{sid}.json").unlink(missing_ok=True)
