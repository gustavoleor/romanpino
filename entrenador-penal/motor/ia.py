"""Conexión con la IA: Ollama (local, gratis) u otro servicio compatible con la API de OpenAI."""
import json, re, urllib.error, urllib.request


class ErrorIA(Exception):
    pass


def _http(url, cuerpo=None, cab=None, espera=600):
    req = urllib.request.Request(url, json.dumps(cuerpo).encode() if cuerpo is not None else None,
                                 {"Content-Type": "application/json", **(cab or {})})
    abrir = urllib.request.urlopen
    if re.match(r"https?://(127\.0\.0\.1|localhost)[:/]", url):  # sin proxy para lo local
        abrir = urllib.request.build_opener(urllib.request.ProxyHandler({})).open
    with abrir(req, timeout=espera) as r:
        return json.loads(r.read())


def modelos_ollama(cfg):
    try:
        return [m["name"] for m in _http(cfg["ollama_url"] + "/api/tags", espera=2).get("models", [])]
    except Exception:
        return None


def estado(cfg):
    if cfg["ia"] == "ninguna":
        return dict(lista=False, motivo="La IA está desactivada en Ajustes.", modelos=[])
    if cfg["ia"] == "nube":
        ok = bool(cfg["nube_url"] and cfg["nube_modelo"] and cfg["nube_clave"])
        return dict(lista=ok, motivo="" if ok else "Faltan datos del servicio en la nube.", modelos=[], modelo=cfg["nube_modelo"])
    ms = modelos_ollama(cfg)
    if ms is None:
        return dict(lista=False, motivo="Ollama no está abierto. Abrilo desde el menú Inicio.", modelos=[])
    ok = cfg["modelo"] in ms or cfg["modelo"] + ":latest" in ms
    return dict(lista=ok, motivo="" if ok else f"Falta descargar el modelo {cfg['modelo']}. Ejecutá INSTALAR.bat o elegí otro en Ajustes.", modelos=ms, modelo=cfg["modelo"])


def preguntar(cfg, sistema, mensajes, esquema=None, temperatura=.3, maximo=1800):
    if isinstance(mensajes, str):
        mensajes = [{"role": "user", "content": mensajes}]
    msgs = [{"role": "system", "content": sistema}] + mensajes
    try:
        if cfg["ia"] == "nube":
            if esquema:
                msgs[0]["content"] += "\nRespondé solo con un objeto JSON válido que cumpla este esquema:\n" + json.dumps(esquema, ensure_ascii=False)
            url = cfg["nube_url"].rstrip("/")
            if not url.startswith("https://"):
                raise ErrorIA("La dirección del servicio en la nube tiene que empezar con https://")
            cuerpo = dict(model=cfg["nube_modelo"], messages=msgs, temperature=temperatura)
            if esquema:
                cuerpo["response_format"] = {"type": "json_object"}
            r = _http(url + "/chat/completions", cuerpo, {"Authorization": "Bearer " + cfg["nube_clave"]}, 180)
            t = r["choices"][0]["message"]["content"]
        elif cfg["ia"] == "ollama":
            cuerpo = dict(model=cfg["modelo"], messages=msgs, stream=False, think=False, keep_alive="20m",
                          options=dict(temperature=temperatura, num_ctx=cfg["contexto"], num_predict=maximo))
            if esquema:
                cuerpo["format"] = esquema
            try:
                r = _http(cfg["ollama_url"] + "/api/chat", cuerpo, espera=1200)
            except urllib.error.HTTPError as e:
                if e.code != 400:
                    raise
                cuerpo.pop("think")  # modelos que no admiten la opción
                r = _http(cfg["ollama_url"] + "/api/chat", cuerpo, espera=1200)
            t = r["message"]["content"]
        else:
            raise ErrorIA("La IA está desactivada.")
    except urllib.error.HTTPError as e:
        det = e.read()[:300].decode("utf-8", "replace")
        raise ErrorIA(f"El servicio de IA respondió con error {e.code}. {det}")
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise ErrorIA(f"No se pudo conectar con la IA ({getattr(e, 'reason', e)}).")
    except (KeyError, IndexError, TypeError):
        raise ErrorIA("El servicio de IA devolvió una respuesta inesperada.")
    t = re.sub(r"<think>.*?</think>", "", t or "", flags=re.S).strip()
    if not esquema:
        if not t:
            raise ErrorIA("La IA no devolvió texto.")
        return t
    m = re.search(r"\{.*\}", t, re.S)
    try:
        d = json.loads(m.group(0))
        assert isinstance(d, dict)
        return d
    except Exception:
        raise ErrorIA("La IA devolvió una respuesta incompleta. Probá de nuevo o elegí otro modelo.")
