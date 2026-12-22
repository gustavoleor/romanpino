"""Transcripción local con faster-whisper. El audio nunca sale de la computadora."""
import importlib.util, threading, time

PISTA = ("Eh, este, bueno, o sea, digamos... Señores jueces, señor fiscal, la defensa sostiene que el imputado, "
         "según el artículo 166, inciso 2, y el artículo 41 bis del Código Penal, eh, no cometió el robo.")
ALUCINACIONES = ("subtítulos realizados por", "amara.org", "gracias por ver el video", "suscríbete", "¡suscribite")
VIVO = "small"  # liviano: muestra el texto mientras se habla. El definitivo lo escribe el modelo elegido en Ajustes.
_modelos, _candados, _carga = {}, {}, threading.Lock()
_estado = dict(cargando="", error="")


def disponible():
    return importlib.util.find_spec("faster_whisper") is not None


def estado(cfg):
    return dict(lista=disponible(), cargado=cfg["voz_final"] in _modelos, cargando=bool(_estado["cargando"]), error=_estado["error"], modelo=cfg["voz_final"])


def _cargar(nombre):
    with _carga:
        if nombre not in _modelos:
            from faster_whisper import WhisperModel
            _estado.update(cargando=nombre, error="")
            try:
                for viejo in [k for k in _modelos if k != VIVO and nombre != VIVO]: _modelos.pop(viejo)  # libera memoria
                _modelos[nombre] = WhisperModel(nombre, device="cpu", compute_type="int8")
            except Exception as e:
                _estado["error"] = "No se pudo cargar el modelo de voz. La primera vez necesita internet para descargarlo."
                raise RuntimeError(_estado["error"]) from e
            finally:
                _estado["cargando"] = ""
        _candados.setdefault(nombre, threading.Lock())
        return _modelos[nombre]


def precargar(cfg):
    def f():
        for n in dict.fromkeys((VIVO, cfg["voz_final"])):
            try:
                _cargar(n)
            except Exception:
                pass
    if disponible():
        threading.Thread(target=f, daemon=True).start()


def _elegir(cfg, final):
    """El modelo definitivo, o el liviano si aquel todavía se está descargando o no se pudo cargar."""
    n = cfg["voz_final"]
    if not final or n == VIVO: return VIVO
    fin = time.time() + 40
    while n not in _modelos and _estado["cargando"] and time.time() < fin: time.sleep(.3)
    if n not in _modelos and _estado["cargando"]: return VIVO
    try: _cargar(n); return n
    except RuntimeError: return VIVO


def _decodificar(archivo):
    """A 16 kHz mono. Se hace acá porque faster-whisper no es compatible con todas las versiones de PyAV."""
    import av, numpy as np
    partes = []
    with av.open(archivo) as c:
        rs = av.AudioResampler(format="s16", layout="mono", rate=16000)
        for cuadro in c.decode(audio=0):
            cuadro.pts = None
            partes += [x.to_ndarray().reshape(-1) for x in rs.resample(cuadro)]
        partes += [x.to_ndarray().reshape(-1) for x in rs.resample(None)]
    return np.concatenate(partes).astype(np.float32) / 32768.0


def transcribir(archivo, cfg, inicio=0.0, final=True, nombres=""):
    """archivo: ruta u objeto binario (wav, mp3, m4a, webm, ogg). nombres: vocabulario del caso.
    Devuelve texto, palabras con tiempos, duración y el modelo usado."""
    if not disponible():
        raise RuntimeError("Falta instalar el reconocimiento de voz. Ejecutá INSTALAR.bat.")
    try:
        audio = _decodificar(archivo)
    except Exception as e:
        raise RuntimeError("No se pudo leer el audio. Probá con un archivo mp3, m4a, wav, ogg o webm.") from e
    nombre = _elegir(cfg, final); m = _cargar(nombre)
    with _candados[nombre]:
        try:
            segs, info = m.transcribe(audio, language="es", beam_size=2 if nombre == VIVO and not final else 5, initial_prompt=PISTA, hotwords=nombres or None, word_timestamps=True,
                                      vad_filter=True, vad_parameters=dict(min_silence_duration_ms=700), condition_on_previous_text=False)
            texto, pal = [], []
            for s in segs:
                if s.no_speech_prob > .85 and s.avg_logprob < -1 or any(a in s.text.lower() for a in ALUCINACIONES):
                    continue
                texto.append(s.text.strip())
                pal += [dict(p=w.word.strip(), i=round(w.start + inicio, 2), f=round(w.end + inicio, 2)) for w in s.words or []]
        except Exception as e:
            raise RuntimeError(f"Falló la transcripción: {e}") from e
    return dict(texto=" ".join(texto), palabras=pal, duracion=round(info.duration, 2), modelo=nombre)
