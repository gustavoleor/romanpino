"""Transcripción local con faster-whisper. El audio nunca sale de la computadora."""
import importlib.util, threading

PISTA = ("Eh, este, bueno, o sea, digamos... Señores jueces, señor fiscal, la defensa sostiene que el imputado, "
         "según el artículo 166, inciso 2, y el artículo 41 bis del Código Penal, eh, no cometió el robo.")
ALUCINACIONES = ("subtítulos realizados por", "amara.org", "gracias por ver el video", "suscríbete", "¡suscribite")
_modelo, _nombre, _candado = None, None, threading.Lock()
_estado = dict(cargando=False, error="")


def disponible():
    return importlib.util.find_spec("faster_whisper") is not None


def estado(cfg):
    return dict(lista=disponible(), cargado=_nombre == cfg["whisper"], cargando=_estado["cargando"], error=_estado["error"], modelo=cfg["whisper"])


def _cargar(nombre):
    global _modelo, _nombre
    if _nombre != nombre:
        from faster_whisper import WhisperModel
        _estado.update(cargando=True, error="")
        try:
            _modelo = WhisperModel(nombre, device="cpu", compute_type="int8")
            _nombre = nombre
        except Exception as e:
            _estado["error"] = "No se pudo cargar el modelo de voz. La primera vez necesita internet para descargarlo."
            raise RuntimeError(_estado["error"]) from e
        finally:
            _estado["cargando"] = False
    return _modelo


def precargar(cfg):
    def f():
        with _candado:
            try:
                _cargar(cfg["whisper"])
            except Exception:
                pass
    if disponible():
        threading.Thread(target=f, daemon=True).start()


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


def transcribir(archivo, cfg, inicio=0.0):
    """archivo: ruta u objeto binario (wav, mp3, m4a, webm, ogg). Devuelve texto, palabras con tiempos y duración."""
    if not disponible():
        raise RuntimeError("Falta instalar el reconocimiento de voz. Ejecutá INSTALAR.bat.")
    with _candado:
        m = _cargar(cfg["whisper"])
        try:
            audio = _decodificar(archivo)
        except Exception as e:
            raise RuntimeError("No se pudo leer el audio. Probá con un archivo mp3, m4a, wav, ogg o webm.") from e
        try:
            segs, info = m.transcribe(audio, language="es", beam_size=2, initial_prompt=PISTA, word_timestamps=True,
                                      vad_filter=True, vad_parameters=dict(min_silence_duration_ms=700), condition_on_previous_text=False)
            texto, pal = [], []
            for s in segs:
                if s.no_speech_prob > .85 and s.avg_logprob < -1 or any(a in s.text.lower() for a in ALUCINACIONES):
                    continue
                texto.append(s.text.strip())
                pal += [dict(p=w.word.strip(), i=round(w.start + inicio, 2), f=round(w.end + inicio, 2)) for w in s.words or []]
        except Exception as e:
            raise RuntimeError(f"Falló la transcripción: {e}") from e
    return dict(texto=" ".join(texto), palabras=pal, duracion=round(info.duration, 2))
