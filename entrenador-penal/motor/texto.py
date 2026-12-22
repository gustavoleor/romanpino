"""Métricas de oratoria y verificación de citas. Todo es determinístico: no usa IA."""
import difflib, re, unicodedata

MULETILLAS = {
    "eh": r"\be+h+m*\b", "em / mm": r"\b(?:e+m+|m{2,})\b", "este…": r"(?<![\w])este(?=\s*(?:,|\.{2,}|…))",
    "o sea": r"\bo\s+sea\b", "digamos": r"\bdigamos\b", "viste": r"(?:,\s*|\b)viste(?=\s*[,.?…]|$)",
    "bueno": r"(?:^|[.,…]\s*)bueno(?=\s*[,.…])", "básicamente": r"\bb[áa]sicamente\b",
    "nada": r"(?:^|[.,…]\s*)(?:y\s+)?nada(?=\s*,)", "tipo": r",\s*tipo\s*,", "como que": r"\bcomo\s+que\b",
    "¿no?": r"[,¿]\s*no\s*\?", "la verdad que": r"\bla\s+verdad\s+(?:es\s+)?que\b", "obviamente": r"\bobviamente\b",
}
VACIAS = set("de la que el en y a los del se las por un para con no una su al lo como más pero sus le ya o este sí porque esta entre cuando muy sin sobre también me hasta hay donde quien desde todo nos durante todos uno les ni contra otros ese eso ante ellos e esto mí antes algunos qué unos yo otro otras otra él tanto esa estos mucho quienes nada muchos cual poco ella estar estas es son fue ser era ha han había tiene porque señor señores jueces juez señoría".split())


def normalizar(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", t)).strip()


def metricas(texto, segundos=0, palabras=None):
    """palabras: [{p, i, f}] con tiempos en segundos (si hubo transcripción de audio)."""
    fichas = re.findall(r"\w+", texto)
    n = len(fichas)
    mul = {k: len(re.findall(r, texto, re.I | re.M)) for k, r in MULETILLAS.items()}
    mul = dict(sorted(((k, v) for k, v in mul.items() if v), key=lambda x: -x[1]))
    total = sum(mul.values())
    seg = float(segundos or 0)
    ppm = round(n / seg * 60) if seg >= 10 and n else None
    pausas = []
    if palabras:
        for a, b in zip(palabras, palabras[1:]):
            d = b["i"] - a["f"]
            if d >= 1.5:
                pausas.append({"en": round(a["f"], 1), "dura": round(d, 1), "despues_de": a["p"].strip()})
    cuenta = {}
    for f in fichas:
        k = f.lower()
        if len(k) > 4 and k not in VACIAS:
            cuenta[k] = cuenta.get(k, 0) + 1
    rep = [{"palabra": k, "veces": v} for k, v in sorted(cuenta.items(), key=lambda x: -x[1]) if v >= 5 and v / max(n, 1) > .018][:5]
    frases = [f for f in re.split(r"[.!?…]+", texto) if f.strip()]
    largo = round(sum(len(re.findall(r"\w+", f)) for f in frases) / len(frases), 1) if frases else 0
    m = dict(palabras=n, segundos=round(seg), ppm=ppm, muletillas=mul, muletillas_total=total,
             muletillas_por_minuto=round(total / (seg / 60), 1) if seg >= 10 else None,
             pausas=pausas, repeticiones=rep, palabras_por_frase=largo)
    m["puntaje"] = puntaje_oratoria(m)
    return m


def puntaje_oratoria(m):
    """0-100. Velocidad 40, muletillas 40, largo de frase 20. Rangos orientativos."""
    if m["palabras"] < 20:
        return 0
    vel = 28
    if m["ppm"]:
        d = max(0, 115 - m["ppm"], m["ppm"] - 160)
        vel = max(0, 40 - d * .8)
    tasa = m["muletillas_por_minuto"]
    if tasa is None:
        tasa = m["muletillas_total"] / m["palabras"] * 135
    mul = max(0, 40 - max(0, tasa - 1) * 6)
    fr = max(0, 20 - max(0, m["palabras_por_frase"] - 25) * .8)
    return round(vel + mul + fr)


def cita_en_texto(cita, texto, umbral=.72):
    """¿La frase que la IA le atribuye al alumno está de verdad en lo que dijo?"""
    c, t = normalizar(cita or "").split(), normalizar(texto).split()
    if len(c) < 3 or not t:
        return False
    if " ".join(c) in " ".join(t):
        return True
    L = len(c)
    for i in range(0, max(1, len(t) - L + 1)):
        v = t[i:i + L]
        if len(set(c) & set(v)) / len(set(c)) >= umbral and difflib.SequenceMatcher(None, c, v).ratio() >= umbral:
            return True
    return False


NUM = r"\d{1,4}(?:\s*(?:bis|ter|qu[aá]ter|quater|quinquies|sexies))?"
RE_ART = re.compile(r"\bart(?:[íi]culos?|s?\.)?\s*(?:n[°º]\s*)?(" + NUM + r"(?:\s*(?:,|y|e|o)\s*" + NUM + r")*)", re.I)
RE_FALLOS = re.compile(r"Fallos[:\s]+(\d{2,3})\s*[:\s]\s*(\d{1,4})", re.I)
RE_CARATULA = re.compile(r"[«\"“]([A-ZÁÉÍÓÚÑ][^»\"”]{3,90}?(?:\bc/|\bs/|\bp\.\s?s\.\s?a\.)[^»\"”]{2,90})[»\"”]")
RE_LIBRO = re.compile(r"(?:\bp[áa]gs?\.\s*\d+|\bp\.\s*\d{2,}|\bed(?:itorial|\.)\s+[A-ZÁÉÍÓÚ]\w+|\bop\.\s*cit)", re.I)
RE_AUTOR = re.compile(r"\b(Soler|Zaffaroni|Roxin|Jakobs|N[úu]ñez|Creus|Donna|Buompadre|D[’']?\s?Alessio|Fontán Balestra|Maier|Cafferata Nores|Bacigalupo|Welzel|Righi|Sancinetti|Baytelman|Duce|Lorenzo|Binder|Ferrajoli|Mir Puig|Jescheck|Laje Anaya|Gavier)\b")


def buscar_citas(texto, corpus, permitidas=()):
    """Lista de citas encontradas con estado: ok (fuente de la clase), existe (está en la biblioteca) o no."""
    out, visto = [], set()
    perm = set(permitidas)

    def add(t, estado, detalle):
        if (t, estado) not in visto:
            visto.add((t, estado)); out.append(dict(cita=t, estado=estado, detalle=detalle))
    for m in RE_ART.finditer(texto):
        # el nombre del código se busca en la misma oración y antes de otra cita
        cola = normalizar(re.split(r"[.;]\s+[A-ZÁÉÍÓÚ«]|\bart[.íi]", texto[m.end():m.end() + 70])[0])
        norma = None
        # el nombre del cuerpo legal más cercano a la cita, si se dijo
        pos = [(p.start(), k) for k, r in (("cppcba", r"\bcpp\b|procesal"), ("cp", r"\bcp\b|\bcodigo penal\b"), ("cn", r"\bcn\b|constitucion"), ("23737", r"\b23\s?737\b|estupefaciente")) if (p := re.search(r, cola))]
        if pos:
            norma = min(pos)[1]
        for num in re.findall(NUM, m.group(1), re.I):
            num = re.sub(r"\s+", " ", num.lower()).replace("quáter", "quater")
            en = [k for k, n in corpus["normas"].items() if num in n["arts"] and (norma is None or k == norma)]
            clase = [k for k in en if f"{k}:{num}" in perm]
            nombre = f"art. {num}"
            if clase:
                add(f"{nombre} {corpus['normas'][clase[0]]['sigla']}", "ok", "Es una fuente de este caso.")
            elif en:
                add(f"{nombre} {corpus['normas'][en[0]]['sigla']}", "existe", "El artículo existe en la biblioteca, pero no está entre las fuentes del caso. Revisá si es pertinente.")
            else:
                add(nombre, "no", "No está en la biblioteca de la app. Verificalo en InfoLeg o SAIJ antes de usarlo.")
    citas = {f["cita"].split(":", 1)[-1].strip(): f for f in corpus["fallos"]}
    for m in RE_FALLOS.finditer(texto):
        k = f"{m.group(1)}:{m.group(2)}"
        f = citas.get(k)
        add(f"Fallos: {k}", "ok" if f else "no", f["caratula"] if f else "Cita de Fallos que no está en la biblioteca. Verificala en sj.csjn.gov.ar.")
    n = normalizar(texto)
    for f in corpus["fallos"]:
        if any(re.search(r"\b" + re.escape(normalizar(c)) + r"\b", n) for c in f["clave"]):
            ok = f"f:{f['id']}" in perm
            add(f["caratula"], "ok" if ok else "existe", f["cita"])
    for m in RE_CARATULA.finditer(texto):
        if not any(normalizar(c) in normalizar(m.group(1)) for f in corpus["fallos"] for c in f["clave"]):
            add(m.group(1), "no", "Fallo que no está en la biblioteca. No lo uses sin verificarlo.")
    for r, d in ((RE_LIBRO, "Referencia a un libro o página que la app no puede verificar."), (RE_AUTOR, "Mención de un autor que la app no puede verificar.")):
        for m in r.finditer(texto):
            add(m.group(0), "no", d)
    return out
